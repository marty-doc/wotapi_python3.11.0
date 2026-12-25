# -*- coding: utf-8 -*-
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom
import packed_section_decoder_encoder as xml_codec


def _to_pretty_xml(root_elem):
    rough = ET.tostring(root_elem, 'utf-8')
    parsed = minidom.parseString(rough)
    pretty = parsed.toprettyxml(indent="\t", encoding="utf-8")
    lines = [l for l in pretty.splitlines() if l.strip() and not l.startswith("<?xml")]
    return "\n".join(lines) + "\n"


def _add_sub(parent, tag, text=None):
    el = ET.SubElement(parent, tag)
    if text is not None:
        el.text = str(text)
    return el


def compute_bounding_box(vertices):
    """Вычисляет Bounding Box (min, max) для списка вершин."""
    if not vertices:
        return (-0.5, -0.5, -0.5), (0.5, 0.5, 0.5)
    xs = [v[0] for v in vertices]
    ys = [v[1] for v in vertices]
    zs = [v[2] for v in vertices]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


def build_visual_and_model(base_game_path, output_dir, vertices, materials,
                           shader_path="shaders/std_effects/PBS_tank.fx",
                           pack_xml=True, lod_extent=300.0, use_processed=True):
    """
    Генерирует пару .visual (или .visual_processed) и .model для WoT 1.0+ (PBR).
    - base_game_path: относительный путь внутри res/ (например, 'vehicles/russian/R01_IS/normal/lod0/Hull')
    - output_dir: папка на диске для сохранения
    - materials: список словарей [{'name': 'hull_mat', 'diffuse': '..._AM.dds', 'normal': '..._ANM.dds', 'gmm': '..._GMM.dds'}, ...]
    - use_processed: True -> сохраняет как .visual_processed (современный стандарт WoT 1.0+), False -> .visual
    """
    base_name = os.path.basename(base_game_path)
    bb_min, bb_max = compute_bounding_box(vertices)

    # 1. Формируем .visual / .visual_processed
    vis_root = ET.Element("root")

    # Иерархия узлов (Scene Root)
    node = _add_sub(vis_root, "node")
    _add_sub(node, "identifier", "Scene Root")
    transform = _add_sub(node, "transform")
    _add_sub(transform, "row0", "1.000000 0.000000 0.000000")
    _add_sub(transform, "row1", "0.000000 1.000000 0.000000")
    _add_sub(transform, "row2", "0.000000 0.000000 1.000000")
    _add_sub(transform, "row3", "0.000000 0.000000 0.000000")

    # RenderSet (связка геометрии и PBR материалов)
    rset = _add_sub(vis_root, "renderSet")
    _add_sub(rset, "treatAsWorldSpaceObject", "false")
    _add_sub(rset, "node", "Scene Root")
    geom = _add_sub(rset, "geometry")
    _add_sub(geom, "vertices", "vertices")
    _add_sub(geom, "primitive", "indices")

    for idx, mat in enumerate(materials):
        pg = _add_sub(geom, "primitiveGroup")
        pg.text = str(idx)
        mat_el = _add_sub(pg, "material")
        _add_sub(mat_el, "identifier", mat.get('name', 'Material_{}'.format(idx)))
        _add_sub(mat_el, "fx", mat.get('fx', shader_path))
        _add_sub(mat_el, "collisionFlags", "0")
        _add_sub(mat_el, "materialKind", "0")

        # PBR текстуры WoT 1.0+
        if mat.get('diffuse'):
            p = _add_sub(mat_el, "property")
            p.text = "diffuseMap"
            _add_sub(p, "Texture", mat['diffuse'])

        if mat.get('normal'):
            p = _add_sub(mat_el, "property")
            p.text = "normalMap"
            _add_sub(p, "Texture", mat['normal'])

        if mat.get('gmm'):
            p = _add_sub(mat_el, "property")
            p.text = "metallicGlossMap"
            _add_sub(p, "Texture", mat['gmm'])

        # Базовые настройки PBR (альфа-тест и двойная сторона)
        p_alpha = _add_sub(mat_el, "property")
        p_alpha.text = "alphaTestEnable"
        _add_sub(p_alpha, "Bool", "true" if mat.get('alpha_test') else "false")

        p_ref = _add_sub(mat_el, "property")
        p_ref.text = "alphaReference"
        _add_sub(p_ref, "Int", str(mat.get('alpha_ref', 0)))

    # Bounding Box
    bbox = _add_sub(vis_root, "boundingBox")
    _add_sub(bbox, "min", "{:.6f} {:.6f} {:.6f}".format(*bb_min))
    _add_sub(bbox, "max", "{:.6f} {:.6f} {:.6f}".format(*bb_max))

    vis_xml_str = _to_pretty_xml(vis_root)

    # 2. Формируем .model (внутри nodelessVisual всегда пишется путь без расширения)
    mod_root = ET.Element("root")
    clean_game_path = base_game_path
    for ext in ('.visual_processed', '.visual'):
        if clean_game_path.endswith(ext):
            clean_game_path = clean_game_path[:-len(ext)]
            break
    _add_sub(mod_root, "nodelessVisual", clean_game_path)

    vis_box = _add_sub(mod_root, "visibilityBox")
    _add_sub(vis_box, "min", "{:.6f} {:.6f} {:.6f}".format(*bb_min))
    _add_sub(vis_box, "max", "{:.6f} {:.6f} {:.6f}".format(*bb_max))

    _add_sub(mod_root, "extent", "{:.1f}".format(lod_extent))
    mod_xml_str = _to_pretty_xml(mod_root)

    # 3. Сохранение (с упаковкой в PackedSection при pack_xml=True)
    vis_ext = ".visual_processed" if use_processed else ".visual"
    vis_out_path = os.path.join(output_dir, base_name + vis_ext)
    mod_out_path = os.path.join(output_dir, base_name + ".model")

    vis_payload = xml_codec.encode_xml(vis_xml_str) if pack_xml else vis_xml_str
    mod_payload = xml_codec.encode_xml(mod_xml_str) if pack_xml else mod_xml_str

    with open(vis_out_path, 'wb') as f:
        f.write(vis_payload)
    with open(mod_out_path, 'wb') as f:
        f.write(mod_payload)

    return mod_out_path, vis_out_path


def parse_visual_and_model(model_path, visual_path):
    """Открывает .model и .visual / .visual_processed (текстовые или PackedSection) и извлекает настройки."""
    with open(model_path, 'rb') as f:
        mod_xml = xml_codec.decode_bytes(f.read())
    with open(visual_path, 'rb') as f:
        vis_xml = xml_codec.decode_bytes(f.read())

    mod_root = ET.fromstring(mod_xml)
    vis_root = ET.fromstring(vis_xml)

    nodeless = mod_root.findtext("nodelessVisual")
    nodeless = nodeless.strip() if nodeless else ""

    materials = []
    for pg in vis_root.findall(".//primitiveGroup"):
        mat_el = pg.find("material")
        if mat_el is None:
            continue
        mat_info = {
            'name': (mat_el.findtext("identifier") or "").strip(),
            'fx': (mat_el.findtext("fx") or "").strip(),
            'diffuse': '',
            'normal': '',
            'gmm': ''
        }
        for prop in mat_el.findall("property"):
            p_name = (prop.text or "").strip()
            tex = (prop.findtext("Texture") or "").strip()
            if p_name == "diffuseMap":
                mat_info['diffuse'] = tex
            elif p_name == "normalMap":
                mat_info['normal'] = tex
            elif p_name == "metallicGlossMap":
                mat_info['gmm'] = tex
        materials.append(mat_info)

    return {
        'nodeless_visual': nodeless,
        'materials': materials,
        'raw_model_xml': mod_xml,
        'raw_visual_xml': vis_xml
    }
