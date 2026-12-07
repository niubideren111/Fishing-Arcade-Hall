# -*- coding=utf-8 -*-
'''
Created on 2016年9月10日

@author: liaoxx
'''


from poker.protocol.rpccore import markRpcCall
from poker.entity.dao import userchip, daoconst, userdata, userlocaldata
from fish.entity.config import FISH_GAMEID
from freetime.util import log as ftlog
from fish.entity import util
import time, copy
from fish.entity import change_notify, mini_game
from fish.servers.util.rpc import remote_table, user_rpc


class ChangeDetail(object):
    def __init__(self, eventId, eventParam):
        self.eventId = eventId
        self.eventParam = eventParam
        self.delta = 0


class UserItem(object):
    def __init__(self, name, count):
        self.name = name
        self.count = count
        self.gainDetail = {}
        self.consumeDetail = {}
        
    @classmethod
    def getEventkey(cls, eventId, eventParam):
        return "%s::%s" % (eventId, str(eventParam))
    
    @classmethod
    def splitEventkey(cls, key):
        eventId, eventParam = key.split("::")
        return eventId, int(eventParam)  
        
    def addChange(self, delta, eventId, eventParam):
        self.count += delta
        key = self.getEventkey(eventId, eventParam)
        if delta >= 0:
            detail = self.gainDetail
        else:
            detail = self.consumeDetail
        if key not in detail:
            detail[key] = ChangeDetail(eventId, eventParam)
        
        detail[key].delta += delta




def loadData(self):
    ret = remote_table.getUserEconomicData(self.userId)
    self.itemMap = {} 
    for k, v in ret.items():
        self.itemMap[k] = UserItem(k, v)
        
    ftlog.info("EconomicData load:", self.userId, ret)
    if self.redisBackup:
        userlocaldata.setEconomicAttrs(self.userId, FISH_GAMEID, ret)
    #tempfix
    self.player.table.increaseGunLevel(self.player)            

def addGain(self, gain, eventId, eventParam):
    ftlog.info("EconomicData addGain:", gain, eventId, eventParam, self.userId)
    ud = []
    gd = []
    items = []                
    
    for item in gain:            
        count = item["count"]
        assetKindId = item["name"]  
        if assetKindId == "score" or assetKindId == "bullet":
            continue    
        if assetKindId == "card":   
            pass
        else:   
            final = self.itemChanged(assetKindId, count, eventId, eventParam)      

            if assetKindId == "user:chip":
                ud.append({"name":"user:chip", "count":final})   
                self.player.refreshBankruptStatus(True)
                #tempfix
                self.player.table.increaseGunLevel(self.player)                     
            elif assetKindId == "user:diamond":
                ud.append({"name":"user:diamond", "count":final})
            elif assetKindId == "user:coupon":
                ud.append({"name":"user:coupon", "count":final})                               
            else:
                items.append({"name":assetKindId, "count":final})
    
    changed = {}
    if ud:
        changed["ud"] = ud
    if gd:
        changed['gd'] = gd
    if items:
        changed["items"] = items
    return changed   
    


from fish.table.economic_data import EconomicData
EconomicData.loadData = loadData
EconomicData.addGain = addGain










