# -*- coding: utf-8 -*-
import os
import primitives_worker as prim_io
import visual_model_worker as vis_io
import dds_texture_worker as dds_io


def save_wot_asset(output_root_dir, game_rel_path, mesh_data, materials_data,
                   pack_xml=True, skinned=False, use_processed=True):
    """
    Главная функция сохранения 3D-модели для вашего редактора.
    Создаёт полный комплект файлов (.model, .visual[_processed], .primitives[_processed], .dds).

    - output_root_dir: корневая папка экспорта (например, 'C:/Games/World_of_Tanks/res_mods/1.26.0.0')
    - game_rel_path: путь внутри res без расширения (например, 'vehicles/russian/R01_IS/normal/lod0/Hull')
    - mesh_data: {'vertices': [...], 'indices': [...], 'material_groups': [...]}
    - materials_data: список словарей с описанием материалов и путями к исходным картинкам
    - use_processed: True -> сохраняет .visual_processed и .primitives_processed (стандарт WoT 1.0+),
                     False -> сохраняет классические .visual и .primitives
    """
    clean_rel_path = game_rel_path
    for ext in ('.model', '.visual_processed', '.visual', '.primitives_processed', '.primitives'):
        if clean_rel_path.endswith(ext):
            clean_rel_path = clean_rel_path[:-len(ext)]
            break

    full_base_path = os.path.join(output_root_dir, clean_rel_path.replace('/', os.sep))
    target_dir = os.path.dirname(full_base_path)
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    # 1. Конвертируем и сохраняем .dds текстуры
    processed_materials = []
    for mat in materials_data:
        mat_copy = dict(mat)
        for tex_key in ('diffuse', 'normal', 'gmm'):
            src_tex = mat.get(tex_key + '_src')
            game_tex_rel = mat.get(tex_key)
            if src_tex and game_tex_rel:
                dst_dds = os.path.join(output_root_dir, game_tex_rel.replace('/', os.sep))
                dds_io.convert_to_dds(src_tex, dst_dds)
        processed_materials.append(mat_copy)

    # 2. Сохраняем геометрию (.primitives_processed или .primitives)
    prim_ext = ".primitives_processed" if use_processed else ".primitives"
    prim_path = full_base_path + prim_ext
    prim_io.build_primitives_file(
        prim_path,
        vertices=mesh_data['vertices'],
        indices=mesh_data['indices'],
        material_groups=mesh_data['material_groups'],
        skinned=skinned
    )

    # 3. Сохраняем .model и .visual_processed (или .visual)
    mod_path, vis_path = vis_io.build_visual_and_model(
        base_game_path=clean_rel_path,
        output_dir=target_dir,
        vertices=mesh_data['vertices'],
        materials=processed_materials,
        pack_xml=pack_xml,
        use_processed=use_processed
    )

    return {
        'model': mod_path,
        'visual': vis_path,
        'primitives': prim_path
    }


def open_wot_asset(model_path, game_res_root=None):
    """
    Главная функция открытия 3D-модели в вашем редакторе.
    Автоматически находит и загружает .model + (.visual_processed / .visual) + (.primitives_processed / .primitives).
    """
    base_no_ext = os.path.splitext(model_path)[0]
    visual_path = base_no_ext + ".visual_processed"
    if not os.path.isfile(visual_path):
        visual_path = base_no_ext + ".visual"

    prim_path = base_no_ext + ".primitives_processed"
    if not os.path.isfile(prim_path):
        prim_path = base_no_ext + ".primitives"

    vis_info = vis_io.parse_visual_and_model(model_path, visual_path)
    mesh_info = prim_io.load_primitives_file(prim_path)

    # Проверяем наличие текстур на диске, если указан корень ресурсов
    if game_res_root:
        for mat in vis_info['materials']:
            for key in ('diffuse', 'normal', 'gmm'):
                rel = mat.get(key)
                if rel:
                    full_tex = os.path.join(game_res_root, rel.replace('/', os.sep))
                    if os.path.isfile(full_tex):
                        mat[key + '_info'] = dds_io.read_dds_info(full_tex)

    return {
        'mesh': mesh_info,
        'visual': vis_info,
        'files': {
            'model': model_path,
            'visual': visual_path,
            'primitives': prim_path
        }
    }
