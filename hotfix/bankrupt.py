# -*- coding=utf-8 -*-
'''
Created on 2017年3月15日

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
from hall.entity import hallconf, bankruptset, moduleConfig
from hall.entity import hallitemutil
from fish.common_table_match.common_table_match_room import CommonTableMatchRoom
from fish.entity.activities import shuangdan
from fish.entity.activities.chinese_new_year import cny
from fish.entity.activities import chinese_new_year
from fish.entity import new_user_guide





def _bkrptSet(self, msg, userId, seatId):
    player = self.players[seatId -1]
    retMsg = MsgPack()
    retMsg.setCmd('bkrptSet')
    retMsg.setResult('gameId', FISH_GAMEID)
    
    reason = 1
    productId = ""
    giftId = 0
    sendTmp = 0
    countDown = 0        
            
    if player.noBkrptSet or not player.bankrupt:
        reason = 1
        ftlog.info("no bankrupt set 1")
    elif not moduleConfig.isModuleOpen("bankruptSet", player.clientChannel):
        reason = 1
        player.noBkrptSet = True
        ftlog.info("no bankrupt set 2", player.clientChannel, player.clientId)
    else:
        waitSeconds = bankruptset.getBankruptSetWaitSeconds()
        ts = int(time.time())
        sendTmp, productId, buyTimes, giftId = bankruptset.getBankruptSetData(userId, ts)
        ftlog.info("bankrupt set data:", sendTmp, productId, buyTimes, giftId, ts)
        if sendTmp > 0:
            if buyTimes > 0 or ts - sendTmp > waitSeconds:
                reason = 1
                player.noBkrptSet = True
                ftlog.info("no bankrupt set 3")
            else:
                reason = 0
                countDown = ts - sendTmp
        else:                
            sendTmp = ts
            wpConf = config.getWeaponConf(player.gunLevel, player.clientId)
            wpMulti = wpConf["multiple"]
            productId, giftId = bankruptset.setBankruptSetData(userId, ts, player.vipLevel,
                                                               player.clientId,
                                                               wpMulti)
            ftlog.info('get bankrupt gift', productId, giftId)
            if not productId:
                reason = 1
                ftlog.info("no bankrupt set 4")
            else:
                reason = 0
                countDown = waitSeconds       
    retMsg.setResult('reason', reason)
    if reason == 0:
        retMsg.setResult('productId', productId)
        retMsg.setResult('giftId', giftId)
        retMsg.setResult('timeStamp', sendTmp)
        retMsg.setResult('countDown', countDown)
    GameMsg.send_msg(retMsg, userId)  
    
    
from fish.table.table_base import FishTableBase
FishTableBase._bkrptSet = _bkrptSet
    
    
    
    
    
    
    
    
    
    
    
    
    
          
