# -*- coding=utf-8 -*-
'''
Created on 2016年12月21日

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
from poker.entity.dao import onlinedata, sessiondata, gamedata, daobase
from poker.entity.dao import userchip, daoconst, userdata, userlocaldata
from fish.entity import config, skill_system
from freetime.core.tasklet import FTTasklet
from fish.servers.util.rpc import remote_table
from fish.entity import util, mini_game
from fish.entity.event import CatchEvent, LeaveTableEvent, GunUpEvent, TableCheckinEvent, TableChargeEvent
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
from hall.entity import hallconf
from hall.entity import hallitemutil
from fish.common_table_match.common_table_match_room import CommonTableMatchRoom




def _sendTableInfo(self, userId, seatId):
    msg = MsgPack()
    msg.setCmd('table_info')
    msg.setResult('gameId', FISH_GAMEID) 
    msg.setResult('roomId', self.roomId)
    msg.setResult('tableId', self.tableId)
    msg.setResult('seatId', seatId)
    msg.setResult('seatNum', self.maxSeatN)
    msg.setResult('minGunLevel', self.runConfig.minGunLevel)
    msg.setResult('isMatch', self.runConfig.isMatch)
    msg.setResult('matchType', self.runConfig.matchType)
    msg.setResult('tStartTime', self._startTime)
    msg.setResult('nowServerTime', time.time())
    msg.setResult('frozen', self.frozen)
    msg.setResult('frozenSeconds', self._frozenSeconds)  
    msg.setResult("frozenTime", self.frozenTime)  
    miniGame = mini_game.getRoomMinigame(self.roomId, userId)
    if not miniGame:
        miniGame = {}
    miniGame["level"] = self.runConfig.miniGameLevel
    msg.setResult("miniGame", miniGame)   
    allPlaying = []
    for p in self.players:
        if p and p.playingMiniGame:
            allPlaying.append(p.seatId)
    msg.setResult('allMiniGameSids', allPlaying)             

    players = []
    for i in xrange(0, self.maxSeatN):
        if self.seats[i].userId != 0:
            info = self._getPlayerInfo(i + 1)
            if info:
                if i+1 == seatId:
                    if info["chip"] == 0:
                        info["bkrpt"] = True
                players.append(info)
            
    msg.setResult('players', players)
    gunUp = self._getUserGunUpInfo(userId, seatId)
    msg.setResult('gunUp', gunUp)
    groups = []
    for i in xrange(0, len(self._fishGroups)):
        group = self._fishGroups[i]
        if group.isAlive(self._getNowTableTime()):
            groups.append(self._getGroupInfo(group))
    for i in xrange(0, len(self._lampFishGroups)):
        group = self._lampFishGroups[i]
        if group.isAlive(self._getNowTableTime()):
            groups.append(self._getGroupInfo(group))                
                            
    msg.setResult("groups", groups)
    
    if isinstance(self.room, CommonTableMatchRoom):
        cmtbInfo = self.room.match.getCmtbInfo(self, self.players[seatId -1])
        if cmtbInfo:
            msg.setResult("cmTbMatch", cmtbInfo)
    
    GameMsg.send_msg(msg, userId)

    retrievedEvlp = day1st.getDay1stData(userId, 'retrievedEvlp', [])
    nowTs = int(time.time())
    ftlog.debug("table info before send evlp:", nowTs)
    if not retrievedEvlp or self.evlpId not in retrievedEvlp:
        if nowTs < self.evlpEndTs:
            player = self.players[seatId - 1]
            player.startSysEvlpTime = nowTs
            player.endSysEvlpTime = nowTs + 3 * 60
            #ftlog.debug("table info send evlp:", nowTs)
            message = MsgPack()
            message.setCmd('fish_evlp')
            message.setResult('gameId', FISH_GAMEID)
            message.setResult('userId', userId )
            message.setResult('action', "prepare")
            message.setResult('startTime', player.startSysEvlpTime)
            message.setResult('evlpId', self.evlpId)
            message.setResult('isSys', 1)
            router.sendToUser(message, userId)

            


def _getPlayerInfo(self, seatId):
    p = self.players[seatId -1]
    info = {}
    if p:
        info["uid"] = p.userId
        info["sid"] = seatId
        info["nm"] = p.name
        info["uLv"] = p.level
        info["gLv"] = p.gunLevel
        info["gLvNow"] = p.nowGunLevel
        info["chip"] = p.chip
        info["dmd"] = p.diamond
        info["bkrpt"] = p.bankrupt
        info["crgId"] = p.gunCrgId
        info["charm"] = p.charm
        info["sex"] = p.sex
        info["vipLv"] = p.vipLevel
        info["purl"] = p.purl
    return info
    
    
from fish.table.table_base import FishTableBase    
FishTableBase._getPlayerInfo = _getPlayerInfo
FishTableBase._sendTableInfo = _sendTableInfo    
    
    
    
    