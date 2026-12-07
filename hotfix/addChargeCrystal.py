# -*- coding=utf-8 -*-
'''
Created on 2017年3月15日

@author: wzf
'''
import time

from fish.entity import config
from fish.entity import change_notify
import freetime.util.log as ftlog

from poker.entity.dao import userdata, gamedata, daobase
from fish.entity.config import FISH_GAMEID
from fish.entity import util
import poker.util.timestamp as pktimestamp
from hall.entity import hallmoduletip

from fish.entity.activity import _isOldActivityOpenAccordTs, getGunUpActivityInfo, getFirstRechargeActivityInfo,  \
                                 getRandomChargeDoubleInfo, _getGunUpReward, _getFirstRechargeReward


def getChargActivityInfo(userId, gameId, clientId):
    if not _isOldActivityOpenAccordTs(allChargeActivityNames[0]):
        return None

    nowTmsp = int(time.time())
    info = getChargeActivityInfo(userId, nowTmsp, allChargeActivityNames[0])
    return {"Id": allChargeActivityNames[0], "info": info}

def getChargCrytalActivityInfo(userId, gameId, clientId):
    if not _isOldActivityOpenAccordTs(allChargeActivityNames[1]):
        return None

    nowTmsp = int(time.time())
    info = getChargeActivityInfo(userId, nowTmsp, allChargeActivityNames[1])
    return {"Id": allChargeActivityNames[1], "info": info}


oldActivities = {
    "GunUp" : getGunUpActivityInfo,
    "FirstRecharge" : getFirstRechargeActivityInfo,
    "charge" : getChargActivityInfo,
    "randomChargeDouble" : getRandomChargeDoubleInfo,
    "charge_crystal" : getChargCrytalActivityInfo,     # 新加万炮大礼包，因为和神器大礼包走相同流程, 以后冲到一定rmb送某礼包都可以走这一套
}

allChargeActivityNames = ["charge",             # 神器大礼包
                          "charge_crystal"      # 万炮大礼包
                          ]

def _getChargeActivityKey(userId, todayStr, chargeAcType):
    return "%s.activity.%d.%s" % (str(chargeAcType), userId, todayStr)


def _setChargeActivityReward(userId, nowTmsp, chargeAcType):
    todayStr = pktimestamp.timeStampToStr(nowTmsp, "%Y-%m-%d")
    key = _getChargeActivityKey(userId, todayStr, chargeAcType)
    daobase.executeUserCmd(userId, "hset", key, "rw", 1)


def addNewCharge(userId, rmbs):
    rmbs = int(rmbs)
    for n in allChargeActivityNames:
        if not _isOldActivityOpenAccordTs(n):
            continue

        conf = config.getChargeActivityConf().get(n)
        #if not conf.get("isOpen", 0):
        #    return
        todayStr = pktimestamp.timeStampToStr(int(time.time()), "%Y-%m-%d")
        key = _getChargeActivityKey(userId, todayStr, n)
        rtRmbs = daobase.executeUserCmd(userId, "hincrby", key, "rmbs", rmbs)
        daobase.executeUserCmd(userId, "expire", key, 48*3600)
        rw = daobase.executeUserCmd(userId, "hget", key, "rw")
        if not rw:
            rw = 0
        rw = int(rw)
        if not rw and rtRmbs >= conf.get("rmbs", 1000):
            hallmoduletip.sendModuleTipEvent(userId, FISH_GAMEID, "act_" + str(n), 1)


def getChargeActivityInfo(userId, nowTmsp, chargeAcType):
    todayStr = pktimestamp.timeStampToStr(nowTmsp, "%Y-%m-%d")
    key = _getChargeActivityKey(userId, todayStr, chargeAcType)
    rmbs, rw = daobase.executeUserCmd(userId, "hmget", key, "rmbs", "rw")

    openConfig = config.getPublic("oldActivity")
    startTs = openConfig.get(chargeAcType).get("startTime")
    endTs = openConfig.get(chargeAcType).get("endTime")

    if not rmbs:
        rmbs = 0
    if not rw:
        rw = 0
    rmbs = int(rmbs)
    rw = int(rw)
    if not rw:
        conf = config.getChargeActivityConf().get(chargeAcType)
        if rmbs >= conf.get("rmbs", 1000):
            satisfy = 1
        else:
            satisfy = 0
    else:
        satisfy = 0
    return {"rmbs": rmbs, "rw": rw, "satisfy": satisfy, "startTime": startTs, "endTs": endTs}


def _getChargeActivityReward(userId, clientId, params, player, broadcastUids, chargeAcType):
    code = 0
    rwx = {}
    conf = config.getChargeActivityConf().get(chargeAcType)
    # isOpen = conf.get("isOpen", 0)
    isOpenAccordTs = _isOldActivityOpenAccordTs(chargeAcType)
    # if not isOpen or not isOpenAccordTs:
    if not isOpenAccordTs:
        code = 2
        ftlog.debug("not open", userId)
    else:
        nowTmsp = int(time.time())
        info = getChargeActivityInfo(userId, nowTmsp, chargeAcType)
        ftlog.debug("info", userId, info)
        if info["rw"] == 1:
            code = 1  # 已领
        elif info["satisfy"] == 0:
            code = 2
        else:
            _setChargeActivityReward(userId, nowTmsp, chargeAcType)
            reward = conf.get("reward", [])
            if not player:
                changed = util.addItems(reward, userId, "FISH_ACTIVITY_CHARGE", 0)
            else:
                changed = player.economicData.addGain(reward, "FISH_ACTIVITY_CHARGE", 0)
            change_notify.changeNotify(userId, FISH_GAMEID, changed, broadcastUids)
            rwx = util.itemListTransfer(reward)
            hallmoduletip.cancelModulesTipFromSystem(userId, ["act_" + chargeAcType], FISH_GAMEID)

    return {"code": code, "rwx": rwx}


def getActivityReward(userId, clientId, actId, params, player, broadcastUids):
    if actId == "GunUp":
        ret = _getGunUpReward(userId, clientId, params, player, broadcastUids)
    elif actId == "FirstRecharge":
        ret = _getFirstRechargeReward(userId, clientId, params, player, broadcastUids)
    elif actId in allChargeActivityNames:
        ret = _getChargeActivityReward(userId, clientId, params, player, broadcastUids, actId)
    else:
        ret = {"code": 3}

    return ret

from fish.entity import activity
activity.getChargActivityInfo = getChargActivityInfo
activity.getChargCrytalActivityInfo = getChargCrytalActivityInfo
activity.oldActivities = oldActivities
activity._getChargeActivityKey = _getChargeActivityKey
activity._setChargeActivityReward = _setChargeActivityReward
activity.addNewCharge = addNewCharge
activity.getChargeActivityInfo = getChargeActivityInfo
activity._getChargeActivityReward = _getChargeActivityReward
activity.getActivityReward = getActivityReward

