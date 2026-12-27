# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_loading/resources/cdn/types.py
import typing
from gui.game_loading.resources.cdn.models import ConfigSequenceModel, ConfigSlideModel, LocalSlideModel, LocalSequenceModel
SequenceType = typing.Union[(ConfigSequenceModel, LocalSequenceModel)]
SlideType = typing.Union[(ConfigSlideModel, LocalSlideModel)]
