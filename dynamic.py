# -*- coding=utf-8 -*-
'''
Created on 2016年12月30日

@author: liaoxx
'''

from freetime.util import log as ftlog
from poker.entity.dao import daoconst, daobase, userdata, gamedata
from fish.entity.config import FISH_GAMEID
from fish.entity import util 
import time

MAX_WEEK_TOTAL = 2000000

def ajustEnergy(player, energy, costChip):
    from fish.table.timeframe_match_table import TimeFrameMatchTable
    if not isinstance(player.table, TimeFrameMatchTable):    
        if player.dynamicAdjustWeekTotal + costChip <= MAX_WEEK_TOTAL and\
            player.dynamicAdjustLeftBet - costChip >= 0:
            energy *= 2
            player.dynamicAdjustWeekTotal += costChip
            player.dynamicAdjustLeftBet -= costChip
            ftlog.debug("dynamicAdjust1 weapon energy:", energy, player.userId)
        else:
            if player.dynamicAdjustBenefitLeftBet >= costChip:
                player.dynamicAdjustBenefitLeftBet -= costChip
                energy *= 2
                ftlog.debug("dynamicAdjust2 weapon energy:", energy, player.userId)
    
    return energy



from fish.entity import dynamic_adjust
dynamic_adjust.ajustEnergy = ajustEnergy


















