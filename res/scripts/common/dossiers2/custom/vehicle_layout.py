# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/dossiers2/custom/vehicle_layout.py
from __future__ import absolute_import
from dossiers2.common.DossierBlockBuilders import *
from dossiers2.common.DossierBlockBuilders import BinarySetDossierBlockBuilder, DictBlockBuilder, ListBlockBuilder, StaticSizeBlockBuilder
from dossiers2.custom.battle_statistics_layouts import *
from dossiers2.custom.battle_statistics_layouts import A7X7_BLOCK_LAYOUT, A7X7_STATS_DEPENDENCIES, A15X15_2_BLOCK_LAYOUT, A15X15_BLOCK_LAYOUT, A15X15_STATS_DEPENDENCIES, A30X30_BLOCK_LAYOUT, CLAN2_BLOCK_LAYOUT, CLAN_BLOCK_LAYOUT, CLAN_STATS_DEPENDENCIES, COMP7_BLOCK_LAYOUT, COMPANY2_BLOCK_LAYOUT, COMPANY_BLOCK_LAYOUT, EPIC_BATTLE_VEHICLE_BLOCK_LAYOUT, FALLOUT_VEHICLE_BLOCK_LAYOUT, FORT_BATTLES_STATS_DEPENDENCIES, FORT_BLOCK_LAYOUT, FORT_SORTIES_STATS_DEPENDENCIES, GLOBAL_MAP_BLOCK_LAYOUT, HISTORICAL_BLOCK_LAYOUT, HISTORICAL_STATS_DEPENDENCIES, MAX_BLOCK_LAYOUT, MAX_COMP7_BLOCK_LAYOUT, MAX_FALLOUT_BLOCK_LAYOUT, RANKED_BLOCK_LAYOUT, RATED_7X7_BLOCK_LAYOUT, VEH_TYPE_FRAGS_DEPENDENCIES, MAX_15x15_BLOCK_LAYOUT
from dossiers2.custom.dependencies import A30X30_STATS_DEPENDENCIES, ACHIEVEMENT7X7_DEPENDENCIES, ACHIEVEMENT15X15_DEPENDENCIES, EPIC_BATTLE_STATS_DEPENDENCIES, FALLOUT_STATS_DEPENDENCIES, FORT_ACHIEVEMENTS_DEPENDENCIES, GLOBAL_MAP_STATS_DEPENDENCIES, RANKED_STATS_DEPENDENCIES
TOTAL_BLOCK_LAYOUT = [
 6, 7, 8, 9, 10]
_totalBlockBuilder = StaticSizeBlockBuilder('total', TOTAL_BLOCK_LAYOUT, {}, [])
_a15x15BlockBuilder = StaticSizeBlockBuilder('a15x15', A15X15_BLOCK_LAYOUT, A15X15_STATS_DEPENDENCIES, [])
_a15x15_2BlockBuilder = StaticSizeBlockBuilder('a15x15_2', A15X15_2_BLOCK_LAYOUT, {}, [])
_clanBlockBuilder = StaticSizeBlockBuilder('clan', CLAN_BLOCK_LAYOUT, CLAN_STATS_DEPENDENCIES, [])
_clan2BlockBuilder = StaticSizeBlockBuilder('clan2', CLAN2_BLOCK_LAYOUT, {}, [])
_companyBlockBuilder = StaticSizeBlockBuilder('company', COMPANY_BLOCK_LAYOUT, {}, [])
_company2BlockBuilder = StaticSizeBlockBuilder('company2', COMPANY2_BLOCK_LAYOUT, {}, [])
_a7x7BlockBuilder = StaticSizeBlockBuilder('a7x7', A7X7_BLOCK_LAYOUT, A7X7_STATS_DEPENDENCIES, [])
_rated7x7BlockBuilder = StaticSizeBlockBuilder('rated7x7', RATED_7X7_BLOCK_LAYOUT, {}, [])
_historicalBlockBuilder = StaticSizeBlockBuilder('historical', HISTORICAL_BLOCK_LAYOUT, HISTORICAL_STATS_DEPENDENCIES, [])
_fortBattlesBlockBuilder = StaticSizeBlockBuilder('fortBattles', FORT_BLOCK_LAYOUT, FORT_BATTLES_STATS_DEPENDENCIES, [])
_fortSortiesBlockBuilder = StaticSizeBlockBuilder('fortSorties', FORT_BLOCK_LAYOUT, FORT_SORTIES_STATS_DEPENDENCIES, [])
_globalMapCommonBlockBuilder = StaticSizeBlockBuilder('globalMapCommon', GLOBAL_MAP_BLOCK_LAYOUT, GLOBAL_MAP_STATS_DEPENDENCIES, [])
_falloutBlockBuilder = StaticSizeBlockBuilder('fallout', FALLOUT_VEHICLE_BLOCK_LAYOUT, FALLOUT_STATS_DEPENDENCIES, [])
_rankedBlockBuilder = StaticSizeBlockBuilder('ranked', RANKED_BLOCK_LAYOUT, RANKED_STATS_DEPENDENCIES, [])
_rankedBlockBuilder_10x10 = StaticSizeBlockBuilder('ranked_10x10', RANKED_BLOCK_LAYOUT, RANKED_STATS_DEPENDENCIES, [])
_a30x30BlockBuilder = StaticSizeBlockBuilder('a30x30', A30X30_BLOCK_LAYOUT, A30X30_STATS_DEPENDENCIES, [])
_epicBattleBlockBuilder = StaticSizeBlockBuilder('epicBattle', EPIC_BATTLE_VEHICLE_BLOCK_LAYOUT, {}, [])
_comp7Season1BlockBuilder = StaticSizeBlockBuilder('comp7Season1', COMP7_BLOCK_LAYOUT, {}, [])
_comp7Season2BlockBuilder = StaticSizeBlockBuilder('comp7Season2', COMP7_BLOCK_LAYOUT, {}, [])
_comp7Season3BlockBuilder = StaticSizeBlockBuilder('comp7Season3', COMP7_BLOCK_LAYOUT, {}, [])
_comp7ArchiveGriffinBlockBuilder = StaticSizeBlockBuilder('comp7ArchiveGriffin', COMP7_BLOCK_LAYOUT, {}, [])
_comp7ArchivePegasusBlockBuilder = StaticSizeBlockBuilder('comp7ArchivePegasus', COMP7_BLOCK_LAYOUT, {}, [])
_comp7ArchiveManticoreBlockBuilder = StaticSizeBlockBuilder('comp7ArchiveManticore', COMP7_BLOCK_LAYOUT, {}, [])
_comp7ArchiveDragonBlockBuilder = StaticSizeBlockBuilder('comp7ArchiveDragon', COMP7_BLOCK_LAYOUT, {}, [])
_maxPopUps = [
 'maxXP', 'maxFrags', 'maxDamage']
_maxFalloutPopUps = _maxPopUps + ['maxWinPoints', 'maxCoins']
_max15x15BlockBuilder = StaticSizeBlockBuilder('max15x15', MAX_15x15_BLOCK_LAYOUT, {}, _maxPopUps)
_max7x7BlockBuilder = StaticSizeBlockBuilder('max7x7', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxHistoricalBlockBuilder = StaticSizeBlockBuilder('maxHistorical', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxFortBattlesBlockBuilder = StaticSizeBlockBuilder('maxFortBattles', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxFortSortiesBlockBuilder = StaticSizeBlockBuilder('maxFortSorties', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxRated7x7BlockBuilder = StaticSizeBlockBuilder('maxRated7x7', MAX_BLOCK_LAYOUT, {}, [])
_maxGlobalMapCommonBlockBuilder = StaticSizeBlockBuilder('maxGlobalMapCommon', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxFalloutBlockBuilder = StaticSizeBlockBuilder('maxFallout', MAX_FALLOUT_BLOCK_LAYOUT, {}, _maxFalloutPopUps)
_maxRankedBlockBuilder = StaticSizeBlockBuilder('maxRanked', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_max30x30BlockBuilder = StaticSizeBlockBuilder('max30x30', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxEpicBattleBlockBuilder = StaticSizeBlockBuilder('maxEpicBattle', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxRankedBlockBuilder_10x10 = StaticSizeBlockBuilder('maxRanked_10x10', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxComp7Season1BlockBuilder = StaticSizeBlockBuilder('maxComp7Season1', MAX_COMP7_BLOCK_LAYOUT, {}, [])
_maxComp7Season2BlockBuilder = StaticSizeBlockBuilder('maxComp7Season2', MAX_COMP7_BLOCK_LAYOUT, {}, [])
_maxComp7Season3BlockBuilder = StaticSizeBlockBuilder('maxComp7Season3', MAX_COMP7_BLOCK_LAYOUT, {}, [])
_maxComp7ArchiveGriffinBlockBuilder = StaticSizeBlockBuilder('maxComp7ArchiveGriffin', MAX_COMP7_BLOCK_LAYOUT, {}, [])
_maxComp7ArchivePegasusBlockBuilder = StaticSizeBlockBuilder('maxComp7ArchivePegasus', MAX_COMP7_BLOCK_LAYOUT, {}, [])
_maxComp7ArchiveManticoreBlockBuilder = StaticSizeBlockBuilder('maxComp7ArchiveManticore', MAX_COMP7_BLOCK_LAYOUT, {}, [])
_maxComp7ArchiveDragonBlockBuilder = StaticSizeBlockBuilder('maxComp7ArchiveDragon', MAX_COMP7_BLOCK_LAYOUT, {}, [])
_vehTypeFragsBlockBuilder = DictBlockBuilder('vehTypeFrags', 'I', 'H', VEH_TYPE_FRAGS_DEPENDENCIES)
_rankedSeasonsBlockBuilder = DictBlockBuilder('rankedSeasons', 'II', 'BB', {})
_maxRankedSeason1BlockBuilder = StaticSizeBlockBuilder('maxRankedSeason1', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxRankedSeason2BlockBuilder = StaticSizeBlockBuilder('maxRankedSeason2', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_maxRankedSeason3BlockBuilder = StaticSizeBlockBuilder('maxRankedSeason3', MAX_BLOCK_LAYOUT, {}, _maxPopUps)
_ACHIEVEMENTS15X15_BLOCK_LAYOUT = [
 69, 
 70, 
 71, 
 72, 
 73, 
 74, 
 75, 
 76, 
 77, 
 78, 
 79, 
 80, 
 81, 
 82, 
 83, 
 84, 
 85, 
 86, 
 87, 
 88, 
 89, 
 90, 
 91, 
 92, 
 93, 
 94, 
 95, 
 96, 
 97, 
 98, 
 99, 
 100, 
 101, 
 102, 
 103, 
 104, 
 105, 
 106, 
 107, 
 108, 
 109, 
 110, 
 111, 
 112, 
 113, 
 114, 
 115, 
 116, 
 117, 
 118, 
 119, 
 120, 
 121, 
 122, 
 123, 
 124, 
 125, 
 126, 
 127, 
 128, 
 129, 
 130, 
 131, 
 132, 
 133, 
 134, 
 135, 
 136, 
 137, 
 138, 
 139, 
 140, 
 141, 
 142, 
 143, 
 144, 
 145, 
 146, 
 147, 
 148, 
 149, 
 150, 
 151, 
 152, 
 153, 
 154, 
 155, 
 156, 
 157, 
 158]
_achievements15x15PopUps = [
 159, 
 160, 
 161, 
 162, 
 163, 
 164, 
 165, 
 166, 
 167, 
 168, 
 169, 
 170, 
 171, 
 172, 
 173, 
 174, 
 134, 
 137, 
 145, 
 147, 
 148, 
 149, 
 150, 
 151, 
 152, 
 153, 
 154]
_achievements15x15BlockBuilder = StaticSizeBlockBuilder('achievements', _ACHIEVEMENTS15X15_BLOCK_LAYOUT, ACHIEVEMENT15X15_DEPENDENCIES, _achievements15x15PopUps)
ACHIEVEMENTS7X7_BLOCK_LAYOUT = [
 176, 177, 178, 
 179, 180, 181, 
 182, 
 183, 184, 185, 186, 
 187, 
 188, 189, 190, 
 191, 192, 193, 194, 
 195, 196, 197, 198, 199, 
 200, 
 201, 
 202, 203, 204, 205, 206, 
 207, 
 208, 209, 210, 211, 
 212, 
 213]
_achievements7x7BlockBuilder = StaticSizeBlockBuilder('achievements7x7', ACHIEVEMENTS7X7_BLOCK_LAYOUT, ACHIEVEMENT7X7_DEPENDENCIES, [])
UNIQUE_VEH_ACHIEVEMENT_VALUES = []
_uniqueVehAchievementPopUps = []
_uniqueVehAchievementBlockBuilder = BinarySetDossierBlockBuilder('uniqueAchievements', UNIQUE_VEH_ACHIEVEMENT_VALUES, {}, _uniqueVehAchievementPopUps)
_SINGLE_ACHIEVEMENTS_VALUES = [
 216, 217, 218, 219, 
 220, 221, 222]
_singleAchievementsPopUps = [216, 217, 218, 219, 
 220, 221, 222]
_singleAchievementsBlockBuilder = BinarySetDossierBlockBuilder('singleAchievements', _SINGLE_ACHIEVEMENTS_VALUES, {}, _singleAchievementsPopUps)
FORT_ACHIEVEMENTS_BLOCK_LAYOUT = [
 224, 225, 226, 227, 228, 229]
_fortPersonalAchievementsPopUps = [
 'soldierOfFortune']
_fortPersonalAchievementsBlockBuilder = StaticSizeBlockBuilder('fortAchievements', FORT_ACHIEVEMENTS_BLOCK_LAYOUT, FORT_ACHIEVEMENTS_DEPENDENCIES, _fortPersonalAchievementsPopUps)
CLAN_ACHIEVEMENTS_BLOCK_LAYOUT = [
 'medalRotmistrov']
_clanAchievementsBlockBuilder = StaticSizeBlockBuilder('clanAchievements', CLAN_ACHIEVEMENTS_BLOCK_LAYOUT, {}, [])
FALLOUT_ACHIEVEMENTS_BLOCK_LAYOUT = [
 233, 234, 235, 236, 
 237, 238, 239, 240, 241, 242, 
 243, 244]
_falloutAchievementsPopUps = ['falloutDieHard']
_falloutAchievementsBlockBuilder = StaticSizeBlockBuilder('falloutAchievements', FALLOUT_ACHIEVEMENTS_BLOCK_LAYOUT, {}, _falloutAchievementsPopUps)
EPIC_BATTLE_ACHIEVEMENTS_BLOCK_LAYOUT = [
 246, 247, 248, 249, 
 250]
_epicBattleAchievementsPopUps = [246, 247, 248, 249, 
 250]
_epicBattleAchievementsBlockBuilder = StaticSizeBlockBuilder('epicBattleAchievements', EPIC_BATTLE_ACHIEVEMENTS_BLOCK_LAYOUT, {}, _epicBattleAchievementsPopUps)
_playerInscriptionsBlockBuilder = ListBlockBuilder('inscriptions', 'H', {})
_playerEmblemsBlockBuilder = ListBlockBuilder('emblems', 'H', {})
_camouflagesBlockBuilder = ListBlockBuilder('camouflages', 'H', {})
COMPENSATION_BLOCK_LAYOUT = [
 'gold']
_compensationBlockBuilder = StaticSizeBlockBuilder('compensation', COMPENSATION_BLOCK_LAYOUT, {}, [])
vehicleDossierLayout = (
 _a15x15BlockBuilder, _a15x15_2BlockBuilder, _clanBlockBuilder,
 _clan2BlockBuilder, _companyBlockBuilder, _company2BlockBuilder, _a7x7BlockBuilder,
 _achievements15x15BlockBuilder, _vehTypeFragsBlockBuilder, _totalBlockBuilder,
 _max15x15BlockBuilder, _max7x7BlockBuilder,
 _playerInscriptionsBlockBuilder, _playerEmblemsBlockBuilder, _camouflagesBlockBuilder,
 _compensationBlockBuilder, _achievements7x7BlockBuilder, _historicalBlockBuilder,
 _maxHistoricalBlockBuilder, _uniqueVehAchievementBlockBuilder, _fortBattlesBlockBuilder,
 _maxFortBattlesBlockBuilder, _fortSortiesBlockBuilder,
 _maxFortSortiesBlockBuilder, _fortPersonalAchievementsBlockBuilder,
 _singleAchievementsBlockBuilder, _clanAchievementsBlockBuilder,
 _rated7x7BlockBuilder, _maxRated7x7BlockBuilder,
 _globalMapCommonBlockBuilder, _maxGlobalMapCommonBlockBuilder,
 _falloutBlockBuilder, _maxFalloutBlockBuilder, _falloutAchievementsBlockBuilder,
 _rankedBlockBuilder, _maxRankedBlockBuilder, _rankedSeasonsBlockBuilder,
 _a30x30BlockBuilder, _max30x30BlockBuilder,
 _epicBattleBlockBuilder, _maxEpicBattleBlockBuilder, _epicBattleAchievementsBlockBuilder,
 _maxRankedSeason1BlockBuilder, _maxRankedSeason2BlockBuilder, _maxRankedSeason3BlockBuilder,
 _rankedBlockBuilder_10x10, _maxRankedBlockBuilder_10x10,
 _comp7Season1BlockBuilder, _maxComp7Season1BlockBuilder,
 _comp7Season2BlockBuilder, _maxComp7Season2BlockBuilder,
 _comp7Season3BlockBuilder, _maxComp7Season3BlockBuilder,
 _comp7ArchiveGriffinBlockBuilder, _maxComp7ArchiveGriffinBlockBuilder,
 _comp7ArchivePegasusBlockBuilder, _maxComp7ArchivePegasusBlockBuilder,
 _comp7ArchiveManticoreBlockBuilder, _maxComp7ArchiveManticoreBlockBuilder,
 _comp7ArchiveDragonBlockBuilder, _maxComp7ArchiveDragonBlockBuilder)
VEHICLE_DOSSIER_BLOCKS = {b.name: b for b in vehicleDossierLayout}
