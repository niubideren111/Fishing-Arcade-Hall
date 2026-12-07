# -*- coding=utf-8 -*-
'''
Created on 2017年1月5日

@author: wzf
'''
import uuid
import time
import string
import random
import copy
import collections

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

class FriendInvite(object):

    ATTR_KEY = 'FRIEND_INVITE'

    INIT_MODEL = {
        'gotDiamond'       : 0,
        'rewardsLeft'      : [],
        'inviterId'        : 0,
        'gotInviteeReward' : 0,
        'dailyRewardTs'    : 0,
        'invitees'         : []

    }

    def getInfo(self, userId):
        _inviteInfo = gamedata.getGameAttrJson(userId, FISH_GAMEID, self.ATTR_KEY, {})

        if not _inviteInfo:
            _inviteInfo = copy.deepcopy(self.INIT_MODEL)
            #if isSave:
            #    gamedata.setGameAttr(userId, FISH_GAMEID, self.ATTR_KEY, json.dumps(_inviteInfo))

        invitees = _inviteInfo.get('invitees')
        if not invitees or not isinstance(invitees, list):
            _inviteInfo['invitees'] = []

        ftlog.debug('get invite reward info: user(%s), info(%s)' % (str(userId), str(_inviteInfo)))

        return _inviteInfo

    def addReward(self, inviterId, type, inviteeId, **kwargs):
        """ 添加可领奖励到rewardsLeft   TODO : lock inviter?????

        :param type: 奖励类型 'inviter' or 'level'
        :param kwargs: 如果是level类型, 则需传入类似level=100的参数
        :return:
        """
        rewardConf = config.getPublic("inviteFriendRewards", {}).get(type)
        if not rewardConf:
            ftlog.warn("Add invite reward error: can not find reward type((%s)) config" % str(type))
            return None

        if not inviterId:
            ftlog.warn("Add invite reward error: illegal inviterId((%s))" % str(inviterId))
            return None

        _inviteInfo = self.getInfo(inviterId)
        rewardInfo = {}
        if type == 'inviter':
            #rewardInfo['from']   = inviteeId
            #rewardInfo['rewardType'] = type
            #rewardInfo['giftId'] = rewardConf.get('giftId')
            #_inviteInfo['inviterId'] = inviterId
            _inviteInfo['invitees'].append(inviteeId)
        elif type == 'level':
            # 是否超过邀请限制
            inviteeLimit = config.getPublic("inviteFriendRewards", {}).get('inviteeLimits', 10)
            if inviteeId in _inviteInfo['invitees'] and _inviteInfo['invitees'].index(inviteeId) >= inviteeLimit:
                return {}
            currentLevel = kwargs.get('level')
            rewardConf = rewardConf.get(str(currentLevel))
            if rewardConf:
                rewardInfo['from']   = inviteeId
                rewardInfo['rewardType']  = str(currentLevel)
                rewardInfo['giftId'] = rewardConf.get('giftId')
            else:
                ftlog.debug('Add gun level reward info: user(%s) current level %d can not reward inviter'
                               % (inviteeId, currentLevel))

        if rewardInfo:
            _inviteInfo['rewardsLeft'].append(rewardInfo)
            hallmoduletip.sendModuleTipEvent(inviterId, FISH_GAMEID, "inviteFriend", 1)

        gamedata.setGameAttr(inviterId, FISH_GAMEID, self.ATTR_KEY, json.dumps(_inviteInfo))
        ftlog.info('Add invite reward succeed: inviterId(%s) reward type(%s) inviteeId(%s)'
                          % (inviterId, type, inviteeId))


        return rewardInfo


    def getInviterReward(self, userId):
        _inviteInfo = self.getInfo(userId)

        code = 0
        rewardInfo = {}
        #if len(_inviteInfo['rewardsLeft']) > 0 and _inviteInfo['gotDiamond'] < 1000:
        if len(_inviteInfo['rewardsLeft']) > 0:
            rewardInfo = _inviteInfo['rewardsLeft'][0]
            reward = config.getGiftConf(rewardInfo['giftId']).get("items", [])
            realReward = copy.deepcopy(reward)

            # 限制只能加到1000上限
            #for r in realReward:
            #    if r['name'] == 'user:diamond':
            #        if _inviteInfo['gotDiamond'] + r['count'] > 1000:
            #            r['count'] = 1000 - _inviteInfo['gotDiamond']
            #        _inviteInfo['gotDiamond'] += r['count']

            changed = util.addItems(realReward, userId, "FISH_FRIEND_INVITER_REWARD", 0)
            ftlog.debug('Add invite reward succeed: add inviter gift %s to user(%s) from(%s) _inviteInfo(%s)'
                          % (str(realReward), str(userId), rewardInfo['from'], str(_inviteInfo)))
            rewardInfo['fromName'] = userdata.getAttrs(rewardInfo['from'], ['name'])
            change_notify.changeNotify(userId, FISH_GAMEID, changed)

            del _inviteInfo['rewardsLeft'][0]
            gamedata.setGameAttr(userId, FISH_GAMEID, self.ATTR_KEY, json.dumps(_inviteInfo))
            if len(_inviteInfo['rewardsLeft']) == 0:
                hallmoduletip.cancelModulesTipFromSystem(userId, ["inviteFriend"], FISH_GAMEID)
        else:
            code = 2

        return code, rewardInfo.get('fromName', ''), rewardInfo.get('giftId', ''), rewardInfo.get('rewardType', '')

    def getInviteeReward(self, userId, inviterId):
        _inviteInfo = self.getInfo(userId)
        gunlevelId = gamedata.getGameAttrInt(userId, FISH_GAMEID, "gunLevel")
        gunlevel = config.getWeaponConf(gunlevelId).get('costChip', 10000)
        ftlog.debug('Add invite reward debug: add invitee gift to user(%s) _inviteInfo(%s) gunLevel(%s)'
                          % (str(userId), str(_inviteInfo), str(gunlevel)))
        if _inviteInfo['gotInviteeReward'] == 1 or gunlevel > 100:
            return 2, '', '', ''
        rewardConf = config.getPublic("inviteFriendRewards", {}).get('invitee')
        reward = config.getGiftConf(rewardConf['giftId']).get("items", [])
        changed = util.addItems(reward, userId, "FISH_FRIEND_INVITEE_REWARD", 0)
        change_notify.changeNotify(userId, FISH_GAMEID, changed)
        _inviteInfo['gotInviteeReward'] = 1
        _inviteInfo['inviterId'] = inviterId
        gamedata.setGameAttr(userId, FISH_GAMEID, self.ATTR_KEY, json.dumps(_inviteInfo))
        ftlog.debug('Add invite reward succeed: add invitee gift %s to user(%s) _inviteInfo(%s)'
                          % (str(reward), str(userId), str(_inviteInfo)))
        fromName = userdata.getAttrs(_inviteInfo['inviterId'], ['name'])

        # 被邀请人目前已经达到的等级奖励给邀请人加上
        selfGunId = gamedata.getGameAttr(userId, FISH_GAMEID, "gunLevel")
        gunlevel = config.getWeaponConf(selfGunId).get('costChip', 0)
        levelRewardConf = config.getPublic("inviteFriendRewards", {}).get('level')
        for k, v in levelRewardConf.items():
            if gunlevel >= int(k):
                self.addReward(inviterId, 'level', userId, level=int(k))

        self.addReward(inviterId, 'inviter', userId)
        _inviteInfo = self.getInfo(inviterId)
        return 0, fromName, rewardConf['giftId'], 'invitee', len(_inviteInfo['invitees'])



    def getDailyInviteReward(self, userId):
        _inviteInfo = self.getInfo(userId)

        nowDayStart = pktimestamp.getDayStartTimestamp()
        ftlog.debug('Add daily invite reward debug: add invitee gift to user(%s) _inviteInfo(%s)'
                          % (str(userId), str(_inviteInfo)))
        if _inviteInfo["dailyRewardTs"] == 0 or _inviteInfo["dailyRewardTs"] <= nowDayStart:

            rewardConf = config.getPublic("inviteFriendRewards", {}).get('dailyInvite')
            reward = config.getGiftConf(rewardConf['giftId']).get("items", [])
            changed = util.addItems(reward, userId, "FISH_FRIEND_DAILY_INVITE_REWARD", 0)
            change_notify.changeNotify(userId, FISH_GAMEID, changed)

            _inviteInfo["dailyRewardTs"] = nowDayStart + 600
            gamedata.setGameAttr(userId, FISH_GAMEID, self.ATTR_KEY, json.dumps(_inviteInfo))
            ftlog.debug('Add daily invite reward succeed: add invitee gift %s to user(%s) _inviteInfo(%s)'
                          % (str(reward), str(userId), str(_inviteInfo)))
            return 0, rewardConf['giftId'], 'dailyInvite'
        else:
            return 2, 0, 'dailyInvite'


from fish.entity import activity
activity.FriendInvite = FriendInvite
from fish.table import table_base
table_base.FriendInvite = FriendInvite
from fish.servers.util import hall_handler
hall_handler.FriendInvite = FriendInvite
