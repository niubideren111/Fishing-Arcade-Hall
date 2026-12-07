# -*- coding=utf-8 -*-
'''
Created on 2016年11月8日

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
from poker.entity.dao import onlinedata, sessiondata, gamedata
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



def getTableScore(self):
    '''
    取得当前桌子的快速开始的评分
    越是最适合进入的桌子, 评分越高, 座位已满评分为0
    '''
    if hasattr(self, "onCmpttTask"):
        if self.onCmpttTask:
            ftlog.debug("11111111111111111")
            return 0
    if hasattr(self, "shutDown"):
        if self.shutDown:
            ftlog.debug("2222222222222")
            return 0            
    if self.maxSeatN <= 0 :
        ftlog.debug("3333333333333333")
        return 1
    if self.playersNum == self.maxSeatN:
        ftlog.debug("44444444444444444")
        return 0
    return (self.playersNum + 1) * 100 / self.maxSeatN


from fish.table.table_base import FishTableBase
FishTableBase.getTableScore = getTableScore





