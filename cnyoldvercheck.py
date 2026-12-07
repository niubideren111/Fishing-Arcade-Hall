# -*- coding:utf-8 -*-
'''
Created On 2017年01月24日

@author: yinpilei
'''

import copy
import time, json, random
import freetime.util.log as ftlog
from freetime.core.timer import FTTimer
from poker.entity.dao import userchip, daobase, gamedata, userdata
from poker.entity.configure import configure
from poker.protocol import router
import poker.util.timestamp as pktimestamp
from hall.entity import hallitem, datachangenotify, hallvip, util
from hall.entity.hallconf import HALL_GAMEID
from fish.entity import change_notify
from fish.entity.config import FISH_GAMEID
from fish.entity.msg import GameMsg
from fish.servers.util.rpc import user_rpc
from fish.entity import config
from fish.entity.activities.chinese_new_year import cny
from poker.util import strutil


# 每日掉落炮竹数量
EVERYDAYDROPFIRECRACKER = 'everydaydropfirecracker'


def _incrCNYAttr(userId, key, value):
    daobase.executeUserCmd(userId, 'incrby', key, value)


def _getCNYDefendAttr(userId, key):
    ftlog.debug('_getCNYDefendAttr', userId, key, type(userId))
    return daobase.executeUserCmd(userId, 'GET', key)


def getCNYDropConfig(subKey):
    sdConfig = configure.getGameJson(FISH_GAMEID, 'chinese_new_year_drop', {},
            configure.DEFAULT_CLIENT_ID)
    if sdConfig is None:
        return {}
    return copy.deepcopy(sdConfig.get(subKey, None))


def _buildCNYKey(name, userId=None, date=None):
    if userId and date:
        return 'chinesenewyear:%s:%s:%s' % (name, userId, date)
    elif userId:
        return 'chinesenewyear:%s:%s' % (name, userId)
    elif date:
        return 'chinesenewyear:%s:%s' % (name, date)
    else:
        return 'chinesenewyear:%s' % (name)


def getFishFirecrackerDrop(player, fishId, roomId, curGunMulti):# {{{
    ''' 获取炮竹掉落数据

        return [{"name":"item:13502", "count": 1},[]]
    '''
    gain = []
    if not cny._inActivity(FISH_GAMEID) or roomId not in getCNYDropConfig('openRooms'):
        return gain
    if player.clientId:
        _, clientVer, _ = strutil.parseClientId(player.clientId)
        if clientVer < 3.789:
            return gain
    userId = player.userId
    maxGunMulti = config.getWeaponConf(player.gunLevel).get("multiple", 0)

    roomProbbBase = getCNYDropConfig('roomProbbBase')
    dropConf = getCNYDropConfig('drop')
    fishProbb, smallProbb, _ = dropConf.get(str(fishId), [0, 0, 0])
    # 其中，rate为fish表中炮竹掉落概率列，
    # cweapon是当前开火的武器倍率，
    # maxweapon是拥有的最大的武器倍率
    # p=rate*(cweapon/maxweapon)
    p = fishProbb * (curGunMulti / float(maxGunMulti))
    dropProbability = random.uniform(0, roomProbbBase)
    if dropProbability > p:
        return gain

    everydayUpperlimit = getCNYDropConfig('everydayUpperlimit')
    curDay = pktimestamp.formatTimeDayShort()
    dataKey = _buildCNYKey(EVERYDAYDROPFIRECRACKER, userId, curDay)
    curDayDropCount = _getCNYDefendAttr(userId, dataKey)
    vipInfo = hallvip.userVipSystem.getVipInfo(userId)
    vipLevel = vipInfo["level"]
    if curDayDropCount >= everydayUpperlimit.get(str(vipLevel), 0):
        return gain

    firecrackerProbability = random.uniform(0, fishProbb)
    if firecrackerProbability > smallProbb:
        gain.append({"name":"item:%d" % cny.bigFirecrackerItemId, "count": 1})
    else:
        gain.append({"name":"item:%d" % cny.smallFirecrackerItemId, "count": 1})
    _incrCNYAttr(userId, dataKey, 1)
    return gain# }}}


from fish.entity.activities import chinese_new_year
chinese_new_year.getFishFirecrackerDrop = getFishFirecrackerDrop
