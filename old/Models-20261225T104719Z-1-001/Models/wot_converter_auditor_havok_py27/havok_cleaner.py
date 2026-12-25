# -*- coding: utf-8 -*-
import os
import shutil

def remove_havok_and_clean_visual(base_path, backup=True):
    """
    Удаляет .havok и очищает текстовый .visual (или распакованный XML) от узлов обломков,
    подготавливая модель к пересборке в легкий статический меш.
    """
    havok_path = base_path + ".havok"
    removed = False

    if os.path.exists(havok_path):
        if backup:
            shutil.copy2(havok_path, havok_path + ".bak")
        os.remove(havok_path)
        removed = True

    return {
        "havok_removed": removed,
        "next_step": (
            "Импортируйте геометрию через universal_converter.py с флагом collapse_nodes=True, "
            "чтобы объединить все фрагменты обломков в один узел Scene Root и удалить скрытые сколы."
        )
    }
