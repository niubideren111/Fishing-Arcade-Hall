# -*- coding=utf-8 -*-
'''
Created on 2017年1月23日

@author: liaoxx
'''

import uuid
import time
import string
import random
import copy
import collections
import os
import importlib

from fish.entity import config
from fish.entity import change_notify
import freetime.util.log as ftlog

from poker.entity.dao import userdata, gamedata, daobase
from fish.entity.config import FISH_GAMEID
import json
from fish.entity import util
from hall.entity import hallstore
from poker.protocol import router
from freetime.entity.msg import MsgPack
from freetime.core.lock import FTRedLock, ftredlock
import poker.util.timestamp as pktimestamp
from hall.entity import hallmoduletip


def _isActivityTsOpen(nowTs, startTs, endTs):
    assert (isinstance(nowTs, int))
    assert (isinstance(startTs, int))
    assert (isinstance(endTs, int))

    # startTs 为 －1表示不开放，endTs 为 －1表示结束时间待定
    if startTs == -1:
        return False

    if startTs > 0 and nowTs <= startTs:
        return False

    if endTs > 0 and nowTs >= endTs:
        return False

    return True


def _isOldActivityOpenAccordTs(acId):
    """  GunUp , FirstRecharge, charg 3个老活动根据配置时间判断是否开启

    新活动是否开启在entity.activities中判断

    :param acId:
    :return:
    """
    openConfig = config.getPublic("oldActivity")
    startTs = openConfig.get(acId).get("startTime")
    endTs = openConfig.get(acId).get("endTime")

    ftlog.debug("startTs %s startTs type %s endTs %s endTs type %s" % (startTs, type(startTs), endTs, type(endTs)))

    if isinstance(startTs, (str, unicode)):
        startTs = pktimestamp.getTimeStampFromStr(startTs, formatTime="%Y-%m-%d %H:%M:%S")

    if isinstance(endTs, (str, unicode)):
        endTs = pktimestamp.getTimeStampFromStr(endTs, formatTime="%Y-%m-%d %H:%M:%S")

    nowTs = int(time.time())
    return _isActivityTsOpen(nowTs, startTs, endTs)


def _getChargeActivityKey(userId, todayStr):
    return "charge.activity.%d.%s" % (userId, todayStr)


def addNewCharge(userId, rmbs):
    if not _isOldActivityOpenAccordTs("charge"):
        return

    conf = config.getChargeActivityConf()
    #if not conf.get("isOpen", 0):
    #    return
    rmbs = int(rmbs)
    todayStr = pktimestamp.timeStampToStr(int(time.time()), "%Y-%m-%d")
    key = _getChargeActivityKey(userId, todayStr)    
    rmbs = daobase.executeUserCmd(userId, "hincrby", key, "rmbs", rmbs)
    daobase.executeUserCmd(userId, "expire", key, 48*3600) 
    rw = daobase.executeUserCmd(userId, "hget", key, "rw")
    if not rw:
        rw = 0
    rw = int(rw)
    if not rw and rmbs >= conf.get("rmbs", 100):
        hallmoduletip.sendModuleTipEvent(userId, FISH_GAMEID, "actCharge", 1)



from fish.entity import activity
activity.addNewCharge = addNewCharge
















