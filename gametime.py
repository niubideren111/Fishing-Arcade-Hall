# -*- coding=utf-8 -*-
'''
Created on 2016年9月23日

@author: liaoxx
'''

from freetime.util import log as ftlog
from poker.entity.game.tables.table_player import TYPlayer
from poker.entity.dao import userchip
from poker.entity.dao import daoconst, daobase, userdata, gamedata
from fish.entity.config import FISH_GAMEID
from fish.servers.util.rpc import remote_table, user_rpc
import time, copy, json
from poker.entity.biz.item.item import TYAssetUtils
from hall.entity import datachangenotify
from fish.entity import skill_system, util
from fish.entity import config, mini_game
from fish.entity.msg import GameMsg
from freetime.entity.msg import MsgPack
from fish.entity import change_notify
from fish.entity.timer import FishTableTimer
from hall.entity import hallvip, hallitem
from fish.table.economic_data import EconomicData
from freetime.core.timer import FTTimer
from fish.entity.event import GameTimeEvent
from fish.entity import daily_quest

def _incrGameTimer(self):
    if self.userId <= 0:
        ftlog.info("GAMETIMEEVENTERROR userId <= 0", self.userId)
        return 
    event = GameTimeEvent(self.userId, FISH_GAMEID, self.table.roomId, self.table.tableId, 1, self)
    from fish.game import TGFish
    TGFish.getEventBus().publishEvent(event)
    self.gameTimeTimer = FTTimer(60, self._incrGameTimer)




from fish.table.player import FishPlayer
FishPlayer._incrGameTimer = _incrGameTimer










