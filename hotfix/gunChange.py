# -*- coding=utf-8 -*-
'''
Created on 2016年9月10日

@author: liaoxx
'''

from copy import deepcopy
import time, random, json
from freetime.util import log as ftlog
from poker.entity.game.tables.table import TYTable
from poker.entity.game.tables.table_seat import TYSeat
from poker.entity.game.tables.table_state import TYTableState
from poker.protocol import runcmd
from hall.entity import dropsystem
from fish.table.table_conf import FishTableConf
from fish.table.player import FishPlayer
from fish.table.fish_group import FishGroup
from freetime.entity.msg import MsgPack
from fish.entity.config import FISH_GAMEID
from fish.entity.msg import GameMsg
from poker.entity.dao import onlinedata, sessiondata, gamedata
from poker.entity.dao import userchip, daoconst, userdata, userlocaldata
from fish.entity import config, skill_system
from freetime.core.tasklet import FTTasklet
from fish.servers.util.rpc import remote_table
from fish.entity import util, mini_game
from fish.entity.event import CatchEvent, LeaveTableEvent
from fish.servers.util.rpc import user_rpc
from fish.entity import change_notify, redenvelope
from fish.entity.timer import FishTableTimer
from poker.entity.configure import gdata
from hall.entity import hallranking 
from poker.util import strutil, keywords
from fish.entity import lottery_task
from fish.entity import dynamic_adjust 
from fish.entity import day1st
from poker.protocol import router
from poker.entity.biz import  bireport
from poker.entity.game.tables.table_sender import TYTableSender
from fish.entity.activity import FriendInvite

#tempfix              
def increaseGunLevel(self, player):
    if hasattr(player, "nowGunLevel"):
        if player.nowGunLevel < self.runConfig.minGunLevel:
            ftlog.debug("increaseGunLevel", player.userId, player.chip, player.nowGunLevel)
            wpConf = config.getWeaponConf(self.runConfig.minGunLevel)
            costChip = wpConf.get("costChip")
            costChip = skill_system.changeChipConsume(player, costChip)   
            if player.chip > costChip:
                player.nowGunLevel = self.runConfig.minGunLevel        
                self._broadcastGunChange(player.seatId, self.runConfig.minGunLevel)

 


def _getGunChange(self, chip, userId, wpId, player):
    wpId2 = config.getMinWeaponId()
    for wp in xrange(wpId - 1, config.getMinWeaponId()-1, -1):
        conf = config.getWeaponConf(wp)
        if not conf:
            continue
        else:
            costChip = conf.get("costChip", 0)
            costChip = skill_system.changeChipConsume(player, costChip)
            if chip >= costChip:
                wpId2 = wp
                break
    return wpId2      
    
        
def _gunChangeAuto(self, chip, userId, seatId, wpId):
    ftlog.debug("gunChangeAuto", userId, seatId)
    wpId2 = self._getGunChange(chip, userId, wpId, self.players[seatId -1])
    if wpId2:
        self.players[seatId -1].nowGunLevel = wpId2
        self._broadcastGunChange(seatId, wpId2)


def _gunChange(self, msg, userId, seatId):
    reason = 0
    gLv = msg.getParam("gLv")
    if not gLv:
        ftlog.warn("gchg glv error")
        return
    player = self.players[seatId -1]
    userGLevel = player.gunLevel
    if gLv > userGLevel:
        reason = 1
    else:
        if gLv < self.runConfig.minGunLevel:
            reason = 2
            nowGunCostChip = config.weaponConf.get(self.runConfig.minGunLevel, {}).get("costChip", 0)
            ftlog.debug("nowGunCostChip", nowGunCostChip)
            if player.chip < nowGunCostChip:
                wpId = self._getGunChange(player.chip, userId, player.nowGunLevel, player)
                ftlog.debug("auto get gun", wpId, userId)
                gLv = wpId
                reason = 0                
    
    retMsg = MsgPack()
    retMsg.setCmd('gchg')
    retMsg.setResult('gameId', FISH_GAMEID)             
    retMsg.setResult('gLv', gLv)
    retMsg.setResult('reason', reason)
    GameMsg.send_msg(retMsg, userId)
    if reason == 0:
        player.nowGunLevel = gLv
        result = retMsg.getKey("result")
        del result["reason"]
        retMsg.setResult("seatId", seatId)
        GameMsg.send_msg(retMsg, self.getBroadcastUids(userId))


def _verifyCatch(self, msg, userId, seatId):
    wpId = msg.getParam("wpId")
    fId = msg.getParam("fId")
    fFlg = msg.getParam("fFlg")  
    player = self.players[seatId - 1]
    wpIdFire = player.getFireWpId(fFlg)
    if wpIdFire:
        player.delFire(fFlg)
    reason = 0
    if not wpIdFire or wpIdFire != wpId:
        ftlog.warn("verify catch wpid not match")
        reason = 2
    else:
        fExists = self._findFish(fId)
        if not fExists:
            ftlog.warn("verify catch fid not match")
            reason = 2  
    if reason == 2:
        self._retVerifyCatch(seatId, userId, fFlg, fId, reason)
    else:
        fishType = self.fishMap.get(fId).get("conf").get("fishType")
        catch, gain, gainChip, exp, multi = self._catchFish(wpId, fishType, player, fId)
        if not catch:
            reason = 1
        else:    
            self._dealCatch(wpId, fId, player, exp, gain)
        self._retVerifyCatch(seatId, userId, fFlg, fId, reason, catch, gain)
        
    #tempfix   
    interval = player.getBulletDisappearSeconds()  
    wpConf = config.getWeaponConf(player.nowGunLevel)
    costChip = wpConf.get("costChip")
    costChip = skill_system.changeChipConsume(player, costChip)        
    if interval == 0 and player.chip < costChip:
        self._gunChangeAuto(player.chip, userId, seatId, player.nowGunLevel)

             
    if player.checkBankrupt:
        if player.chip == 0:                
            if interval == 0:
                interval = player.getBulletDisappearSeconds()
                player.checkBankruptTimer.cancel()
                player.checkBankrupt = False
                self._bankrupt(None, userId, seatId)
        else:
            player.checkBankruptTimer.cancel()
            player.checkBankrupt = False  


def doTableCallOwn(self, msg, userId, seatId, action, clientId):
    player = None
    if seatId > 0 and seatId <= self.maxSeatN :
        player = self.players[seatId - 1]
        if(not player or userId != player.userId 
           or self.seats[seatId - 1].userId != userId
           or userId == 0) :
            playerUid = player.userId if player else 0
            ftlog.warn('doTableCallOwn, the userId is wrong !', userId, seatId, action,
                        'player.userId=', playerUid, clientId)
            return True
    else:
        ftlog.warn("invalid seatId")
        return False
    
    self.actionMap2["gchg"] = self._gunChange
        
    func = self.actionMap2.get(action)
    if func:
        func(msg, userId, seatId)
        return True
    else:
        ftlog.warn("not reconized action:", action)
        return False



def _doTableCall(self, msg, userId, seatId, action, clientId):
    '''
    桌子内部处理所有的table_call命令
    子类需要自行判定userId和seatId是否吻合
    '''
    player = None
    if seatId > 0 and seatId <= self.maxSeatN :
        player = self.players[seatId - 1]
        if(not player or userId != player.userId 
           or self.seats[seatId - 1].userId != userId
           or userId == 0) :
            playerUid = player.userId if player else 0
            ftlog.warn('_doTableCall, the userId is wrong !', userId, seatId, action,
                        'player.userId=', playerUid, clientId)
            return True
    else:
        if action not in ["add_fish_group", "freeze_release", "dump_data", "robot_leave"]:
            ftlog.warn("invalid seatId")
            return False
        
    self.actionMap["catch"] = self._verifyCatch
    func = self.actionMap.get(action)
    if func:
        func(msg, userId, seatId)
        return True
    else:
        ftlog.warn("not reconized action:", action)
        return False




from fish.table.table_base import FishTableBase
FishTableBase.increaseGunLevel = increaseGunLevel
FishTableBase._getGunChange = _getGunChange
FishTableBase._gunChangeAuto = _gunChangeAuto
FishTableBase._gunChange = _gunChange
FishTableBase._verifyCatch = _verifyCatch
FishTableBase.doTableCallOwn = doTableCallOwn
FishTableBase._doTableCall = _doTableCall



















