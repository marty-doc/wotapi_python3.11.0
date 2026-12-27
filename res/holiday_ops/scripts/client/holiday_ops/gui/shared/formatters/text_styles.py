# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/shared/formatters/text_styles.py
from __future__ import absolute_import
from gui.shared.formatters.text_styles import _formatText
__all__ = ('nyAmber', 'nyCrystal', 'nyEmerald', 'nyIron')

def nyAmber(text):
    return _formatText('nyAmber', text)


def nyIron(text):
    return _formatText('nyIron', text)


def nyCrystal(text):
    return _formatText('nyCrystal', text)


def nyEmerald(text):
    return _formatText('nyEmerald', text)
