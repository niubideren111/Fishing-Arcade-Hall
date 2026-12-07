# -*- coding=utf-8 -*-
'''
Created on 2017年3月6日

@author: liaoxx
'''
from copy import deepcopy
import time, random, json
from freetime.util import log as ftlog
from poker.entity.game.tables.table import TYTable
from poker.entity.game.tables.table_seat import TYSeat
from poker.entity.game.tables.table_state import TYTableState
from poker.protocol import runcmd
from hall.entity import dropsystem
from fish.table.table_conf import FishTableConf
from fish.table.player import FishPlayer
from fish.table.fish_group import FishGroup
from freetime.entity.msg import MsgPack
from fish.entity.config import FISH_GAMEID
from fish.entity.msg import GameMsg
from poker.entity.dao import onlinedata, sessiondata, gamedata, daobase
from poker.entity.dao import userchip, daoconst, userdata, userlocaldata
from fish.entity import config, skill_system
from freetime.core.tasklet import FTTasklet
from fish.servers.util.rpc import remote_table
from fish.entity import util, mini_game
from fish.entity.event import CatchEvent, LeaveTableEvent, GunUpEvent, TableCheckinEvent, TableChargeEvent
from fish.servers.util.rpc import user_rpc
from fish.entity import change_notify, redenvelope
from fish.entity.timer import FishTableTimer
from poker.entity.configure import gdata
from hall.entity import hallranking 
from poker.util import strutil, keywords
from fish.entity import lottery_task
from fish.entity import dynamic_adjust 
from fish.entity import day1st
from poker.protocol import router
from poker.entity.biz import  bireport
from poker.entity.game.tables.table_sender import TYTableSender
from fish.entity.activity import FriendInvite
from hall.entity import hallconf, bankruptset, moduleConfig
from hall.entity import hallitemutil
from fish.common_table_match.common_table_match_room import CommonTableMatchRoom
from fish.entity.activities import shuangdan
from fish.entity.activities.chinese_new_year import cny
from fish.entity.activities import chinese_new_year
from fish.entity import new_user_guide


def _getCrystal(self, player, fishConf, wpConf):
    ret = []
    if self.bigRoomId in [28003, 28004] and player.clientVersion >= 3.789\
        and wpConf["multiple"] >= 1000:
        crystalProbb = fishConf["crystalProbb"]
        rint = random.randint(1, 10000)
        if rint <= crystalProbb:
            crystals = ["item:13111", "item:13112","item:13113","item:13114"]
            ret.append({"name": random.choice(crystals), "count": 1})
    return ret
