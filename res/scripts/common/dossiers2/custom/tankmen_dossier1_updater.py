# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/dossiers2/custom/tankmen_dossier1_updater.py
from __future__ import absolute_import
import dossiers2, struct
__TANKMAN_LAYOUT_10 = [
 3, 
 4, 5, 6, 
 7, 8, 9, 10, 11, 12, 13, 
 14, 15, 16, 17, 18, 
 19, 20, 
 21, 22, 23, 24, 25, 
 26, 27, 28, 29, 
 30, 31, 32, 
 33, 
 34, 35, 
 36, 37, 38, 39, 40, 41, 42, 
 43, 44, 45, 46, 
 47, 48, 
 49, 50, 51, 52, 53, 54, 
 55, 56, 57, 58, 
 59, 60, 
 61, 62, 63, 
 64, 65, 66, 67]
__TANKMAN_LAYOUT_11 = [
 3, 
 9, 
 36, 37, 38, 39, 40, 41, 42, 68, 
 51, 52, 53, 54, 
 55, 
 56, 57, 58, 
 69, 70, 71, 
 72, 73, 74]
__TANKMAN_LAYOUT_12 = [
 3, 
 9, 
 36, 37, 38, 39, 40, 41, 42, 68, 
 51, 52, 53, 54, 
 55, 
 56, 57, 58, 75, 
 76, 77, 78, 79, 80, 
 81, 82]
__TANKMAN_LAYOUT_13 = [
 3, 
 9, 
 36, 37, 38, 39, 40, 41, 42, 68, 
 51, 52, 53, 54, 
 55, 
 56, 57, 58, 75, 
 76, 77, 78, 79, 80, 
 81, 82, 83]
__TANKMAN_LAYOUT_14 = [
 3, 
 9, 
 36, 37, 38, 39, 40, 41, 42, 68, 
 51, 52, 53, 54, 
 55, 
 56, 57, 58, 75, 
 76, 77, 78, 79, 80, 
 81, 82, 83, 84, 
 71]
__RECORD_PACKING_10 = {'spotted': ('I', 4, 4000000001L), 
   'medalCarius': ('B', 1, 4), 
   'medalHalonen': ('B', 1, 201), 
   'invader': ('H', 2, 60001), 
   'medalFadin': ('B', 1, 201), 
   'armorPiercer': ('B', 1, 1), 
   'damageReceived': ('I', 4, 4000000001L), 
   'sniperSeries': ('H', 2, 60001), 
   'battleLifeTime': ('I', 4, 4000000001L), 
   'battleHeroes': ('H', 2, 60001), 
   'medalOskin': ('B', 1, 201), 
   'droppedCapturePoints': ('I', 4, 4000000001L), 
   'defender': ('H', 2, 60001), 
   'xp': ('I', 4, 4000000001L), 
   'medalLeClerc': ('B', 1, 4), 
   'invincibleSeries': ('B', 1, 201), 
   'supporter': ('H', 2, 60001), 
   'maxInvincibleSeries': ('B', 1, 201), 
   'steelwall': ('H', 2, 60001), 
   'medalAbrams': ('B', 1, 4), 
   'maxFrags': ('B', 1, 201), 
   'fragsBeast': ('I', 4, 4000000001L), 
   'maxDiehardSeries': ('B', 1, 201), 
   'winAndSurvived': ('I', 4, 4000000001L), 
   'killingSeries': ('B', 1, 201), 
   'lastBattleTime': ('I', 4, 4000000001L), 
   'piercingSeries': ('B', 1, 201), 
   'diehard': ('B', 1, 1), 
   'maxSniperSeries': ('H', 2, 60001), 
   'medalKay': ('B', 1, 4), 
   'medalEkins': ('B', 1, 4), 
   'handOfDeath': ('B', 1, 1), 
   'frags': ('I', 4, 4000000001L), 
   'sniper': ('H', 2, 60001), 
   'medalPoppel': ('B', 1, 4), 
   'warrior': ('H', 2, 60001), 
   'titleSniper': ('B', 1, 1), 
   'treesCut': ('H', 2, 60001), 
   'maxXP': ('H', 2, 60001), 
   'medalWittmann': ('B', 1, 201), 
   'survivedBattles': ('I', 4, 4000000001L), 
   'medalBurda': ('B', 1, 201), 
   'maxPiercingSeries': ('B', 1, 201), 
   'battlesCount': ('I', 4, 4000000001L), 
   'scout': ('H', 2, 60001), 
   'beasthunter': ('B', 1, 1), 
   'kamikaze': ('B', 1, 201), 
   'raider': ('B', 1, 201), 
   'diehardSeries': ('B', 1, 201), 
   'medalBillotte': ('B', 1, 201), 
   'medalLavrinenko': ('B', 1, 4), 
   'medalKolobanov': ('B', 1, 201), 
   'wins': ('I', 4, 4000000001L), 
   'lumberjack': ('B', 1, 1), 
   'losses': ('I', 4, 4000000001L), 
   'damageDealt': ('I', 4, 4000000001L), 
   '_version': ('H', 2, 32767), 
   'medalKnispel': ('B', 1, 4), 
   'medalOrlik': ('B', 1, 201), 
   'maxKillingSeries': ('B', 1, 201), 
   'shots': ('I', 4, 4000000001L), 
   'invincible': ('B', 1, 1), 
   'frags8p': ('I', 4, 4000000001L), 
   'capturePoints': ('I', 4, 4000000001L), 
   'directHits': ('I', 4, 4000000001L)}
__RECORD_PACKING_11 = {'medalFadin': ('H', 2, 60001), 
   'defender': ('H', 2, 60001), 
   'supporter': ('H', 2, 60001), 
   'sniper': ('H', 2, 60001), 
   'medalHoroshilov': ('H', 2, 60001), 
   'scout': ('H', 2, 60001), 
   'medalKolobanov': ('H', 2, 60001), 
   'invader': ('H', 2, 60001), 
   'warrior': ('H', 2, 60001), 
   'medalWittmann': ('H', 2, 60001), 
   'medalBillotte': ('H', 2, 60001), 
   '_version': ('H', 2, 32767), 
   'evileye': ('H', 2, 60001), 
   'medalHalonen': ('H', 2, 60001), 
   'steelwall': ('H', 2, 60001), 
   'medalDeLaglanda': ('H', 2, 60001), 
   'battlesCount': ('I', 4, 4000000001L), 
   'medalOskin': ('H', 2, 60001), 
   'medalTamadaYoshio': ('H', 2, 60001), 
   'medalErohin': ('H', 2, 60001), 
   'medalOrlik': ('H', 2, 60001), 
   'medalBurda': ('H', 2, 60001), 
   'medalLister': ('H', 2, 60001), 
   'medalHeroesOfRassenai': ('H', 2, 60001)}
__RECORD_PACKING_12 = {'medalFadin': ('H', 2, 60001), 
   'defender': ('H', 2, 60001), 
   'supporter': ('H', 2, 60001), 
   'medalLehvaslaiho': ('H', 2, 60001), 
   'medalPascucci': ('H', 2, 60001), 
   'sniper': ('H', 2, 60001), 
   'scout': ('H', 2, 60001), 
   'medalKolobanov': ('H', 2, 60001), 
   'medalLafayettePool': ('H', 2, 60001), 
   'invader': ('H', 2, 60001), 
   'warrior': ('H', 2, 60001), 
   'medalWittmann': ('H', 2, 60001), 
   'medalRadleyWalters': ('H', 2, 60001), 
   'medalBillotte': ('H', 2, 60001), 
   '_version': ('H', 2, 32767), 
   'evileye': ('H', 2, 60001), 
   'medalHalonen': ('H', 2, 60001), 
   'steelwall': ('H', 2, 60001), 
   'medalTarczay': ('H', 2, 60001), 
   'battlesCount': ('I', 4, 4000000001L), 
   'medalOskin': ('H', 2, 60001), 
   'medalDumitru': ('H', 2, 60001), 
   'medalBrunoPietro': ('H', 2, 60001), 
   'medalOrlik': ('H', 2, 60001), 
   'medalBurda': ('H', 2, 60001), 
   'medalNikolas': ('H', 2, 60001)}
__RECORD_PACKING_13 = {'medalFadin': ('H', 2, 60001), 
   'heroesOfRassenay': ('H', 2, 60001), 
   'defender': ('H', 2, 60001), 
   'supporter': ('H', 2, 60001), 
   'medalLehvaslaiho': ('H', 2, 60001), 
   'medalPascucci': ('H', 2, 60001), 
   'sniper': ('H', 2, 60001), 
   'scout': ('H', 2, 60001), 
   'medalKolobanov': ('H', 2, 60001), 
   'medalLafayettePool': ('H', 2, 60001), 
   'invader': ('H', 2, 60001), 
   'warrior': ('H', 2, 60001), 
   'medalWittmann': ('H', 2, 60001), 
   'medalRadleyWalters': ('H', 2, 60001), 
   'medalBillotte': ('H', 2, 60001), 
   '_version': ('H', 2, 32767), 
   'evileye': ('H', 2, 60001), 
   'medalHalonen': ('H', 2, 60001), 
   'steelwall': ('H', 2, 60001), 
   'medalTarczay': ('H', 2, 60001), 
   'battlesCount': ('I', 4, 4000000001L), 
   'medalOskin': ('H', 2, 60001), 
   'medalDumitru': ('H', 2, 60001), 
   'medalBrunoPietro': ('H', 2, 60001), 
   'medalOrlik': ('H', 2, 60001), 
   'medalBurda': ('H', 2, 60001), 
   'medalNikolas': ('H', 2, 60001)}
__RECORD_PACKING_14 = {'medalHalonen': ('H', 2, 60001), 
   'medalFadin': ('H', 2, 60001), 
   'heroesOfRassenay': ('H', 2, 60001), 
   'defender': ('H', 2, 60001), 
   'supporter': ('H', 2, 60001), 
   'steelwall': ('H', 2, 60001), 
   'medalLehvaslaiho': ('H', 2, 60001), 
   'medalPascucci': ('H', 2, 60001), 
   'medalTarczay': ('H', 2, 60001), 
   'sniper': ('H', 2, 60001), 
   'battlesCount': ('I', 4, 4000000001L), 
   'scout': ('H', 2, 60001), 
   'medalOskin': ('H', 2, 60001), 
   'medalKolobanov': ('H', 2, 60001), 
   'medalLafayettePool': ('H', 2, 60001), 
   'medalOrlik': ('H', 2, 60001), 
   'medalDumitru': ('H', 2, 60001), 
   'invader': ('H', 2, 60001), 
   'medalBrunoPietro': ('H', 2, 60001), 
   'medalRadleyWalters': ('H', 2, 60001), 
   'medalDeLanglade': ('H', 2, 60001), 
   'medalTamadaYoshio': ('H', 2, 60001), 
   'warrior': ('H', 2, 60001), 
   'medalWittmann': ('H', 2, 60001), 
   'medalBurda': ('H', 2, 60001), 
   'medalNikolas': ('H', 2, 60001), 
   'medalBillotte': ('H', 2, 60001), 
   '_version': ('H', 2, 32767), 
   'evileye': ('H', 2, 60001)}

def __getVersion(compDescr):
    return struct.unpack('<H', compDescr[0:2])[0]


def __buildRecordsFmt(recordsLayout, recordPackings):
    fmt = '<'
    for record in recordsLayout:
        packing = recordPackings[record]
        fmt += packing[0]

    return fmt


def updateDossierCompDescr(compDescr):
    data = {}
    verDescr = __getVersion(compDescr)
    recordsLayout = __TANKMAN_LAYOUT_14
    record_packing = __RECORD_PACKING_14
    if verDescr == 10:
        recordsLayout = __TANKMAN_LAYOUT_10
        record_packing = __RECORD_PACKING_10
    elif verDescr == 11:
        recordsLayout = __TANKMAN_LAYOUT_11
        record_packing = __RECORD_PACKING_11
    elif verDescr == 12:
        recordsLayout = __TANKMAN_LAYOUT_12
        record_packing = __RECORD_PACKING_12
    elif verDescr == 13:
        recordsLayout = __TANKMAN_LAYOUT_13
        record_packing = __RECORD_PACKING_13
    fmt = __buildRecordsFmt(recordsLayout, record_packing)
    values = struct.unpack(fmt, compDescr)
    for index, record in enumerate(recordsLayout):
        data[record] = values[index]

    d2 = dossiers2.getTankmanDossierDescr()
    total = d2.expand('total')
    total.eventsEnabled = False
    total['battlesCount'] = data['battlesCount']
    achievements = d2.expand('achievements')
    achievements.eventsEnabled = False
    for record in [8, 9, 10, 11, 12, 13, 14, 
     15, 16, 17, 18, 19, 20, 
     21, 
     22, 23, 24, 
     25, 26, 27, 28, 29, 
     30, 31, 
     32, 33, 
     34]:
        achievements[record] = data.get(record, 0)

    return d2.makeCompDescr()
