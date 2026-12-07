# -*- coding:utf-8 -*-
'''
Created On 2017年01月23日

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


# 新年保卫战排行榜
CNYRANK = 'rank'
# 显示排行榜数量
SHOWRANKCOUNT = 50


def _buildCNYKey(name, userId=None, date=None):
    if userId and date:
        return 'chinesenewyear:%s:%s:%s' % (name, userId, date)
    elif userId:
        return 'chinesenewyear:%s:%s' % (name, userId)
    elif date:
        return 'chinesenewyear:%s:%s' % (name, date)
    else:
        return 'chinesenewyear:%s' % (name)


def _getRankList():
    rankList = daobase.executeMixCmd("ZREVRANGE", _buildCNYKey(CNYRANK),
                                     0, 50, "WITHSCORES")
    return rankList


def _getRanking(self, userId):# {{{
    rankingList = _getRankList()
    if not rankingList:
        return None
    rankDatas = []
    myself = {'score': 0, 'rank': -1}
    tabs = []
    rank = 0
    for i in xrange(0, len(rankingList), 2):
        ruserId, rscore = rankingList[i: i+2]
        detail = {}
        rank += 1
        ruserId = int(ruserId)
        if ruserId == userId:
            myself['score'] = rscore
            myself['rank'] = rank
            if rank > SHOWRANKCOUNT:
                myself['rank'] = -1
                break
        if rank > SHOWRANKCOUNT:
            continue
        ftlog.debug('getRanking: ', rankingList, ruserId, rscore, type(ruserId), type(rscore))
        name, purl = userdata.getAttrs(ruserId, ['name', 'purl'])
        from hall.entity import hallvip
        vipInfo  = hallvip.userVipSystem.getVipInfo(ruserId)
        viplevel = vipInfo["level"]
        detail['rankValue'] = rscore
        detail['name'] = str(name) if name else ''
        detail['vip'] = viplevel
        detail['headUrl'] = str(purl) if purl else ''
        rankDatas.append({
            'userId':ruserId,
            'rank': rank,
            'detail':detail,
        })

    tabs.append({'myself': myself})
    tabs.append({'rankDatas': rankDatas})
    return tabs# }}}


from fish.entity.activities import chinese_new_year
chinese_new_year._getRankList = _getRankList
chinese_new_year.CNYDefend._getRanking = _getRanking
