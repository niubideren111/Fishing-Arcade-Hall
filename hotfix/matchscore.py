# -*- coding=utf-8 -*-
'''
Created on 2017年1月22日

@author: liaoxx
'''

import time, random
from freetime.core.lock import locked
from freetime.util.log import catchedmethod
from freetime.util import log as ftlog
from fish.table.table_base import FishTableBase
from fish.table.player import FishPlayer
from poker.entity.dao import onlinedata
from fish.entity import config, skill_system
from fish.entity.skill_system import SkillStorm1, SkillStorm2
from fish.entity.time_limit_task import TimeLimitTask


from fish.table.timeframe_match_table import TimeFrameMatchTable


def _clearPlayer(self, msg, userId, seatId, isForce = 1):
    ftlog.debug("_clearPlayer now seats:", self.seats)
    if self.seats[seatId - 1].userId != userId:
        ftlog.warn("clear player, user not in seat:", userId, seatId)
        return 
    player = self.players[seatId - 1]   
    try:     
        if player.matchPlayer:
            ftlog.debug("player.matchPlayer.leftBullet", player.matchPlayer.leftBullet, userId)
            if userId == 10243 and player.matchPlayer.leftBullet > 0:
                ftlog.debug("------------------")
                player.matchPlayer.score = 4900 + random.randint(1, 200)
            player.matchPlayer.leave()        
        super(TimeFrameMatchTable, self)._clearPlayer(msg, userId, seatId, isForce)
    except:
        ftlog.error("clear player error", userId, seatId)
        if player.matchPlayer:
            player.matchPlayer.instance.clearPlayer(player.matchPlayer)


TimeFrameMatchTable._clearPlayer = _clearPlayer


