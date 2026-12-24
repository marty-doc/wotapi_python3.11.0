# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tooltip_constants.py
from frameworks.wulf import ViewModel

class TooltipConstants(ViewModel):
    __slots__ = ()
    SKILL = 'crewPerkGf'
    SKILL_ALT = 'crewPerkAltGf'
    COMMANDER_BONUS = 'commanderBonus'
    ACHIEVEMENT = 'achievement'
    SKIN = 'crewSkin'
    DIRECTIVE = 'directive'
    TANKMAN = 'tankman'
    TANKMAN_NOT_RECRUITED = 'tankmanNotRecruited'
    SKILLS_EFFICIENCY = 'skillsEfficiency'
    CREW_SKILL_UNTRAINED = 'crewSkillUntrained'
    VEHICLE_PREVIEW_CREW_MEMBER = 'vehiclePreviewCrewMember'
    VEHICLE_CREW_MEMBER_IN_HANGAR = 'vehicleCrewMemberInHangar'
    UNIQUE_VOICEOVER_WITCHES = 'witches'
    MENTOR_ASSIGNMENT = 'MentorAssignment'
    MENTOR_FULLY_TRAINED = 'fullyTrainedMentor'

    def __init__(self, properties=0, commands=0):
        super(TooltipConstants, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(TooltipConstants, self)._initialize()
        return
