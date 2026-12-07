# -*- coding=utf-8 -*-
'''
Created on 2017年3月15日

@author: wzf
'''
import time

import freetime.util.log as ftlog
from poker.util import strutil
from fish.entity.activity import _isOldActivityOpenAccordTs, allChargeActivityNames, getChargeActivityInfo

def getChargCrytalActivityInfo(userId, gameId, clientId):
    if not _isOldActivityOpenAccordTs(allChargeActivityNames[1]):
        return None

    clientOs, clientVer, channal = strutil.parseClientId(clientId)
    ftlog.debug("clientId, clientOs, clientVer, channal, clientVer < 3.80",
                     clientId, clientOs, str(clientVer), channal, str(clientVer < 3.80))
    if clientVer < 3.80:
        return None

    nowTmsp = int(time.time())
    info = getChargeActivityInfo(userId, nowTmsp, allChargeActivityNames[1])
    return {"Id": allChargeActivityNames[1], "info": info}

from fish.entity import activity
activity.getChargCrytalActivityInfo = getChargCrytalActivityInfo
activity.oldActivities['charge_crystal'] = getChargCrytalActivityInfo
