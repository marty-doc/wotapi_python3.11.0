# -*- coding: utf-8 -*-
from packed_section import (
    PackedNode, encode_packed_section,
    TYPE_SECTION, TYPE_STRING, TYPE_INT, TYPE_FLOAT, TYPE_BOOL
)

def save_visual_processed(filepath, bbox_min, bbox_max, materials, batchable=True, casts_shadow=True):
    """
    Генерация оптимизированного .visual_processed для движка BigWorld/Core.
    materials: список словарей [{'name': 'mat1', 'diffuse': '...', 'normal': '...', 'gmm': '...'}, ...]
    """
    root = PackedNode("root")

    # 1. Единый корневой узел Scene Root (минимум нагрузки на CPU)
    scene_node = root.add_child("node")
    scene_node.add_child("identifier", "Scene Root", TYPE_STRING)
    transform = scene_node.add_child("transform")
    transform.add_child("row0", (1.0, 0.0, 0.0), TYPE_FLOAT)
    transform.add_child("row1", (0.0, 1.0, 0.0), TYPE_FLOAT)
    transform.add_child("row2", (0.0, 0.0, 1.0), TYPE_FLOAT)
    transform.add_child("row3", (0.0, 0.0, 0.0), TYPE_FLOAT)

    # 2. Единый renderSet со ссылкой на секции из .primitives_processed
    rset = root.add_child("renderSet")
    rset.add_child("treatAsWorldSpaceObject", False, TYPE_BOOL)
    rset.add_child("node", "Scene Root", TYPE_STRING)

    geom = rset.add_child("geometry")
    geom.add_child("vertices", "vertices", TYPE_STRING)
    geom.add_child("primitive", "indices", TYPE_STRING)

    # 3. Группы материалов (1 группа = 1 Draw Call)
    for idx, mat in enumerate(materials):
        pg = geom.add_child("primitiveGroup", idx, TYPE_INT)

        m_node = pg.add_child("material")
        m_node.add_child("identifier", mat.get("name", "mat_{0}".format(idx)), TYPE_STRING)
        m_node.add_child("fx", mat.get("fx", "shaders/std_effects/PBS_ext.fx"), TYPE_STRING)
        m_node.add_child("collisionFlags", 0, TYPE_INT)
        m_node.add_child("materialKind", 0, TYPE_INT)
        m_node.add_child("castsShadow", bool(casts_shadow), TYPE_BOOL)
        m_node.add_child("doubleSided", bool(mat.get("double_sided", False)), TYPE_BOOL)

        if mat.get("diffuse"):
            p = m_node.add_child("property", "diffuseMap", TYPE_STRING)
            p.add_child("Texture", mat["diffuse"], TYPE_STRING)

        if mat.get("normal"):
            p = m_node.add_child("property", "normalMap", TYPE_STRING)
            p.add_child("Texture", mat["normal"], TYPE_STRING)

        if mat.get("gmm"):
            p = m_node.add_child("property", "metallicGlossMap", TYPE_STRING)
            p.add_child("Texture", mat["gmm"], TYPE_STRING)

    # 4. Точный BoundingBox для деквантования set3/ и Frustum Culling
    bbox = root.add_child("boundingBox")
    bbox.add_child("min", tuple(float(x) for x in bbox_min), TYPE_FLOAT)
    bbox.add_child("max", tuple(float(x) for x in bbox_max), TYPE_FLOAT)

    # 5. Разрешение статического батчинга
    root.add_child("batchable", bool(batchable), TYPE_BOOL)

    encode_packed_section(filepath, root)
