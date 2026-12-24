# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/cgf_components/sequence_components.py
from __future__ import absolute_import
import CGF
from cgf_script.registration import registerComponent

@registerComponent
class SequenceSnapshotComponent(object):
    editorTitle = 'Sequence Snapshot'
    domain = CGF.Domain.Client


@registerComponent
class SequencePauseComponent(object):
    editorTitle = 'Sequence Pause'
    domain = CGF.Domain.Client
