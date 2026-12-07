# -*- coding=utf-8 -*-
'''
Created on 2016年12月30日

@author: liaoxx
'''


import datetime, copy

from fish.entity import config
from freetime.util import log as ftlog
from fish.entity.config import FISH_GAMEID
from fish.entity import change_notify
from fish.entity.event import CatchEvent,\
    FinishMatchEvent, WinCmpttTaskEvent, UseItemEvent, UseDiamondEvent,\
    LotteryEvent, ActiveExpressionEvent, GetMiniGameCardEvent, GameTimeEvent,\
    TableChargeEvent, TableCheckinEvent
from  hall.entity.monthcheckin import MonthCheckinOkEvent
from poker.entity.dao import daobase
from poker.protocol import router
from freetime.entity.msg import MsgPack
from fish.entity import util
from hall.entity import hallmoduletip
from fish.entity.activities.shuangdan import shuangdan
from poker.entity.events.tyevent import ChargeNotifyEvent


KEY_EXPIRE_TIME = 3600 * 48




def getDailyQuestReward(self, userId, level, player, broadcastUids):
    reason = 0
    reward = []
    rewardedLevels = self._getUserQuestRewardData(userId)
    if level in rewardedLevels:
        reason = 1
    else:
        userData = self._getUserQuestData(userId)
        conf = config.getDailyQuestConf()
        totalActiveValue = 0
        for k,v in conf.items():
            count = v.get("count", 0)
            activeValue = v.get("activeValue", 0)
            userCount = userData.get(str(k), 0)
            if userCount >= count:
                totalActiveValue += activeValue
        levelConfig = config.getDailyQuestRewardConf().get(level, {})
        activeValue = levelConfig.get("activeValue", 0)
        if totalActiveValue < activeValue:
            reason = 2
        else:
            reward = copy.deepcopy(levelConfig.get("reward", []))
            reward = shuangdan.dailyQuest(reward, userId, FISH_GAMEID, level)
            if not player:
                from fish.entity import util
                changed = util.addItems(reward, userId, "DTASK_REWARD", 0)
            else:
                changed = player.economicData.addGain(reward, "DTASK_REWARD", 0)
            change_notify.changeNotify(userId, FISH_GAMEID, changed, broadcastUids)
            rewardedLevels.append(level)
            self._insertQuestRewarded(userId, level)
            
            allRewardActiveValuesConf = config.getDailyQuestRewardActivieValues()
            allRewardActiveValue = []
            for actv in allRewardActiveValuesConf:
                if actv <= totalActiveValue:
                    allRewardActiveValue.append(actv)
            if len(allRewardActiveValue) == len(rewardedLevels):
                hallmoduletip.cancelModulesTipFromSystem(userId, ["actDailyTk"], FISH_GAMEID)
            
    return reason, rewardedLevels, reward
    
    
    
        
from fish.entity.daily_quest import DailyQuestSystem        
DailyQuestSystem.getDailyQuestReward = getDailyQuestReward
        
        
        