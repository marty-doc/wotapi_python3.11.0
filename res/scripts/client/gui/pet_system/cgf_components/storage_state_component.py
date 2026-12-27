# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/pet_system/cgf_components/storage_state_component.py
import CGF
from cgf_script.registration import ComponentProperty, registerComponent
from gui.pet_system.constants import StorageStateKey

@registerComponent
class StorageStateComponent(object):
    group = 'Pet system'
    editorTitle = 'Pet Storage State Component'
    domain = CGF.Domain.Client
    names = {name: name for name in StorageStateKey.ALL}
    storageObjectKey = ComponentProperty(type=CGF.PropertyType.String, editorName='storage object key', value='active', annotations={'comboBox': names})
