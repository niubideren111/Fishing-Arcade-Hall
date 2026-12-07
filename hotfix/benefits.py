# -*- coding=utf-8 -*-
'''
Created on 2016年10月13日

@author: liaoxx
'''

from hall.entity.hallbenefits import TYBenefitsSystemImpl
from fish.entity import config
from freetime.util import log as ftlog
from hall.entity.hallbenefits import TYUserBenefitsDataDaoImpl
import poker.entity.events.tyeventbus as pkeventbus
from poker.entity.events.tyevent import EventConfigure
from hall.entity.hallbenefits import TYBenefitsSystem, TYUserBenefitsData
from fish.entity.config import FISH_GAMEID
from freetime.entity.msg import MsgPack
from fish.entity.msg import GameMsg
import poker.entity.dao.userchip as pkuserchip
from poker.entity.dao import gamedata
import time, json
import poker.util.timestamp as pktimestamp
from hall.entity import hallvip, hallconf, hallitem, datachangenotify
import poker.entity.dao.daoconst as pkdaoconst
from fish.entity import change_notify
from fish.entity.event import ChipChangeEvent
from poker.entity.events.tyevent import BenefitSentEvent


def doBenefitsOnLogin(self, userId):
    fishBenefits = gamedata.getGameAttrJson(userId, FISH_GAMEID, "fishBenefits")
    if fishBenefits and fishBenefits.get("hasGot") != 1: 
        now = int(time.time())
        endTime = fishBenefits["timestamp"] + fishBenefits["seconds"]
        if (pktimestamp.getDayStartTimestamp(now)
        != pktimestamp.getDayStartTimestamp(fishBenefits["timestamp"])):
            spanDay = True
        else:
            spanDay = False
        
        if not spanDay:
            chip = pkuserchip.getUserChipAll(userId) 
            if chip > 0:
                self._returnBenefitsTimes(userId) 
#                     self._sendBenefitsCancelMsg(userId)
            else:              
                seconds = endTime - now
                if seconds < 0:
                    seconds = 0
                self._sendBenefitsCountdownMsg(userId, seconds)
        else:
            fishBenefits["hasGot"] = 1
            fishBenefits["gotTime"] = now
            gamedata.setGameAttr(userId, FISH_GAMEID, "fishBenefits", json.dumps(fishBenefits))                
            userBenefits = self.loadUserBenefits(FISH_GAMEID, userId, now)
            self._sendBenefits(FISH_GAMEID, userBenefits)
            msg = MsgPack()
            msg.setCmd('fish_benefits')
            msg.setResult('gameId', FISH_GAMEID) 
            msg.setResult('userId', userId)
            msg.setResult('action', "yesterday_send")
            msg.setResult('chip', userBenefits.totalSendChip) 
            GameMsg.send_msg(msg, userId)  
    else:
        userGuideStep = gamedata.getGameAttrInt(userId, FISH_GAMEID, "userGuideStep")
        if not userGuideStep:
            return             
        tmstmp = int(time.time())
        userBenefits = self.loadUserBenefits(FISH_GAMEID, userId, tmstmp)
        chip = pkuserchip.getUserChipAll(userId)
        if userBenefits.hasLeftTimes() and chip < userBenefits.minChip:            
            userBenefits.times += 1
            timeIndex = userBenefits.times - 1 if userBenefits.times <= len(self._sendCountDown)\
                                                else len(self._sendCountDown) - 1            
            self._recordCountDown(userId, userBenefits.times, self._sendCountDown[timeIndex], tmstmp)
            self._benefitsDao.saveUserBenefitsData(userId, TYUserBenefitsData(userBenefits.times, tmstmp))
            self._sendBenefitsCountdownMsg(userId, self._sendCountDown[timeIndex])
        
      
from fish.entity.benefits import TYBenefitsSystemFish   
TYBenefitsSystemFish.doBenefitsOnLogin = doBenefitsOnLogin  






   