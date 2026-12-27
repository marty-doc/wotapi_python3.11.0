# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/__init__.py
from __future__ import absolute_import

def registerUmgPresenters():
    from gui.impl.gen import R
    from gui.shared.system_factory import registerDynamicUmgIntroPresenters, registerDynamicUmgInfoPagePresenters, registerDynamicUmgWinbackPresenters
    from holiday_ops.gui.impl.lobby.user_missions.presenters.info_page_presenter import InfoPagePresenter
    from holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter import IntroPresenter
    from holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter import WinbackIntroPresenter
    userMissions = R.aliases.holiday_ops.user_missions
    registerDynamicUmgIntroPresenters(userMissions.HoIntro(), IntroPresenter)
    registerDynamicUmgInfoPagePresenters(userMissions.InfoPage(), InfoPagePresenter)
    registerDynamicUmgWinbackPresenters(userMissions.WinbackIntro(), WinbackIntroPresenter)
    return


def registerHolidayBanner():
    from gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container import EventBannersContainer
    from gui.prb_control import prb_utils
    from holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner import HolidayEventBanner
    EventBannersContainer().registerEventBanner(HolidayEventBanner)
    prb_utils.addBannerEntryPointValidatorMethod(HolidayEventBanner.NAME, HolidayEventBanner.isEntryPointAvailable, 'HolidayOpsPersonality')
    from gui.shared.system_factory import registerUserMissionPlugins
    from holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter import HangarBannerPresenter
    registerUserMissionPlugins((HangarBannerPresenter,))
    return
