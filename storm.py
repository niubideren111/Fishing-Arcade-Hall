# -*- coding=utf-8 -*-
'''
Created on 2016年12月30日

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



def _calcFishReward(self, player, wpConf, fishConf):
    gain, _gainChip = super(TimeFrameMatchTable, self)._calcFishReward(player, wpConf, fishConf)
    gainChipNew = int(wpConf["multiple"] * fishConf["score"])        
    for g in gain:
        if g["name"] == "user:chip":
            g["count"] = gainChipNew
            break        
    score = fishConf["score"]
    now = int(time.time())
    for skillId, skill in player.getPlayingSkill().items():
        ftlog.debug("skillId", player.userId, skillId)
        if isinstance(skill, (SkillStorm1, SkillStorm2)) and skill.inEffect(now):
            if player.vipLevel >= 5:
                ftlog.debug("xxskillId", player.userId, skillId, 0.6)
                score = int(score * 0.6)
            else:
                ftlog.debug("xxskillId", player.userId, skillId, 0.8)
                score = int(score * 0.8)                    
            break        
    ftlog.debug("add score", score)
    player.matchPlayer.addScore(score)
    gain.append({"name": "score", "count": player.matchPlayer.score})
    if fishConf["fishType"]  == 1501:
        gain.append({"name":"bullet", "count": 100})
        player.matchPlayer.addBullet(100)        
    gain.append({"name": "leftBullet", "count": player.matchPlayer.leftBullet})
    return gain, gainChipNew


from fish.table.timeframe_match_table import TimeFrameMatchTable
TimeFrameMatchTable._calcFishReward = _calcFishReward















