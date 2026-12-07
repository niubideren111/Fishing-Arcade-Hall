# -*- coding:utf-8 -*-
'''
Created On 2017年03月07日

@author: yinpilei
'''


import copy
import time, json, random
import freetime.util.log as ftlog
from freetime.core.timer import FTTimer
from freetime.core.tasklet import FTTasklet
from poker.entity.dao import userchip, daobase, gamedata, userdata, sessiondata
from poker.entity.configure import configure
from poker.protocol import router
import poker.util.timestamp as pktimestamp
from poker.entity.biz.message import message
from poker.entity.biz.message.message import AttachmentAsset
from poker.util import strutil
from hall.entity import hallitem, datachangenotify, hallvip, util
from hall.entity.hallconf import HALL_GAMEID
from fish.entity.config import FISH_GAMEID


SHOWRANKCOUNT = {
    "huawei": 20,
    "leshiphone": 10
}

from fish.entity.activities import recharge_rank
recharge_rank.SHOWRANKCOUNT = SHOWRANKCOUNT
