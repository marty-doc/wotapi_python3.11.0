# -*- coding: utf-8 -*-
import os
import xml.etree.ElementTree as ET

def _indent_xml(elem, level=0):
    i = "\n" + level * "\t"
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + "\t"
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
        for child in elem:
            _indent_xml(child, level + 1)
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
    else:
        if level and (not elem.tail or not elem.tail.strip()):
            elem.tail = i

def write_single_model(filepath, visual_rel_path, extent, parent_rel_path=None):
    """
    Создает один .model файл.
    visual_rel_path: путь от папки res/ без расширения
    extent: дистанция видимости в метрах
    """
    root = ET.Element("root")

    vis_node = ET.SubElement(root, "nodefullVisual")
    vis_node.text = visual_rel_path.replace("\\", "/")

    if parent_rel_path:
        parent_node = ET.SubElement(root, "parent")
        parent_node.text = parent_rel_path.replace("\\", "/")

    ext_node = ET.SubElement(root, "extent")
    ext_node.text = "{0:.1f}".format(float(extent))

    _indent_xml(root)
    tree = ET.ElementTree(root)
    with open(filepath, "wb") as f:
        tree.write(f, encoding="utf-8", xml_declaration=False)

def generate_lod_chain(output_dir, model_base_name, res_rel_dir, lod_extents):
    """
    Автоматическая генерация всей цепочки .model файлов.
    lod_extents: например [25.0, 60.0] или [45.0, 100.0, 200.0]
    """
    res_rel_dir = res_rel_dir.strip("/\\").replace("\\", "/")
    total_lods = len(lod_extents)
    created_files = []

    for idx, extent in enumerate(lod_extents):
        suffix = "" if idx == 0 else "_lod{0}".format(idx)
        filename = "{0}{1}.model".format(model_base_name, suffix)
        full_path = os.path.join(output_dir, filename)

        visual_rel = "{0}/{1}{2}".format(res_rel_dir, model_base_name, suffix)

        if idx + 1 < total_lods:
            next_suffix = "_lod{0}".format(idx + 1)
            parent_rel = "{0}/{1}{2}".format(res_rel_dir, model_base_name, next_suffix)
        else:
            parent_rel = None

        write_single_model(full_path, visual_rel, extent, parent_rel)
        created_files.append(full_path)

    return created_files
