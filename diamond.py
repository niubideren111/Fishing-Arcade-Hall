# -*- coding=utf-8 -*-
'''
Created on 2017年2月21日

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
from hall.entity import hallconf
from hall.entity import hallitemutil
from fish.common_table_match.common_table_match_room import CommonTableMatchRoom
from fish.entity.activities import shuangdan
from fish.entity.activities.chinese_new_year import cny
from fish.entity.activities import chinese_new_year


def _gainDiamond(self, player, fishConf, wpConf):
    probb = fishConf["diamondProbb"]
    diamondNum = 0
    maxLevel = config.getWeaponConf(player.gunLevel).get("multiple", 0)
    nowLevel = wpConf.get("multiple", 0)           
    getProbb = False
    if maxLevel <= 300:
        upGunLv, _, _, _, consume = self._getGunUpConf(player.gunLevel)
        if upGunLv > 0:
            upCsumDiamond = consume.get("dmd",100000000)
            if player.diamond >= 2 * upCsumDiamond:
                probb = 0
                getProbb = True
                ftlog.debug("player.diamond more than 2 * upCsumDiamond", 
                            player.diamond, upCsumDiamond, player.userId)                                 
    if (not getProbb) and player.level >= 8:
        probb = int(probb * 0.5 * (float(nowLevel)/maxLevel))
        ftlog.debug("gain diamond probb:", probb, player.userId)
    if probb > 10000:
        probb = 10000
    randx = random.randint(1, 10000)
    if randx <= probb:
        diamondNum = fishConf["diamondNum"]
    return diamondNum

from fish.table.table_base import FishTableBase
FishTableBase._gainDiamond = _gainDiamond







