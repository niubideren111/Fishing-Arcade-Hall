# -*- coding=utf-8 -*-
'''
Created on 2016年12月27日

@author: liaoxx
'''
import time
from freetime.core.lock import locked
from freetime.util.log import catchedmethod
from freetime.util import log as ftlog
from fish.table.table_base import FishTableBase
from fish.table.player import FishPlayer
from poker.entity.dao import onlinedata
from fish.entity import config, skill_system
from fish.entity.skill_system import SkillStorm1, SkillStorm2
from fish.entity.time_limit_task import TimeLimitTask    



@catchedmethod
@locked
def playerMatchEnd(self, msg, userId, seatId):
    ftlog.info("player end match", userId, self.tableId, seatId)
    player = self.players[seatId - 1]
    if not player:
        ftlog.error("playerMatchEnd, player None", userId, self.tableId, seatId)
        return
    if userId == 0:
        userId = player.userId
    try:
        self._clearPlayer(None, userId, seatId, 0)        
        matchPlayer = player.matchPlayer
        if userId == 10243:
            raise Exception("playerMatchEnd error 10243")
        matchPlayer.instance.doPlayerEndMatch(matchPlayer, player)
    except:
        ftlog.error("playerMatchEnd", userId, seatId)
        if player.matchPlayer:
            player.matchPlayer.instance.clearPlayer(player.matchPlayer)





from fish.table.timeframe_match_table import TimeFrameMatchTable
TimeFrameMatchTable.playerMatchEnd = playerMatchEnd




















































