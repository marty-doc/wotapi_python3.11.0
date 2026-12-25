# -*- coding: utf-8 -*-
import os
import subprocess
from PIL import Image

def is_power_of_two(n):
    return (n > 0) and ((n & (n - 1)) == 0)

def prepare_texture_size(img, target_size=256, force_half_res=False):
    """Приводит размер к целевому (по умолчанию легкие 256x256, для GMM 128x128)"""
    size = target_size // 2 if force_half_res else target_size
    size = max(4, size)
    if not is_power_of_two(size):
        size = 1 << (size - 1).bit_length()

    if img.size != (size, size):
        img = img.resize((size, size), Image.LANCZOS)
    return img

def convert_to_dds(src_path, dst_dir, tex_type, target_size=256, texconv_path="texconv.exe"):
    """
    Подготовка и сжатие текстуры в оптимальный DDS для WoT (Python 2.7 + Pillow + texconv.exe).
    tex_type: 'AM' (Albedo), 'ANM' (Normal), 'GMM' (Gloss/Metal/AO)
    target_size: базовый размер (256 для легких моделей, 512 для крупных)
    """
    base_name = os.path.splitext(os.path.basename(src_path))[0]
    temp_tga = os.path.join(dst_dir, base_name + "_temp.tga")
    img = Image.open(src_path)

    if tex_type == 'AM':
        img = prepare_texture_size(img, target_size=target_size)
        has_alpha = False
        if img.mode == 'RGBA':
            extrema = img.getextrema()
            if extrema[3][0] < 255:
                has_alpha = True

        if has_alpha:
            img.save(temp_tga)
            bc_format = "BC3_UNORM_SRGB"
        else:
            img.convert("RGB").save(temp_tga)
            bc_format = "BC1_UNORM_SRGB"

    elif tex_type == 'ANM':
        img = prepare_texture_size(img, target_size=target_size).convert("RGBA")
        r, g, b, _ = img.split()
        zero = Image.new("L", img.size, 0)
        # Упаковка каналов под DXT5nm (0, G, 0, R)
        dxt5nm = Image.merge("RGBA", (zero, g, zero, r))
        dxt5nm.save(temp_tga)
        bc_format = "BC3_UNORM"

    elif tex_type == 'GMM':
        # Карта материалов всегда в 2 раза меньше по разрешению для экономии VRAM
        img = prepare_texture_size(img, target_size=target_size, force_half_res=True).convert("RGB")
        img.save(temp_tga)
        bc_format = "BC1_UNORM"
    else:
        raise ValueError("Неизвестный тип текстуры: " + str(tex_type))

    cmd = [
        texconv_path,
        "-f", bc_format,
        "-m", "0",
        "-if", "FANT",
        "-y",
        "-nologo",
        "-o", dst_dir,
        temp_tga
    ]
    subprocess.check_call(cmd)

    generated_dds = os.path.join(dst_dir, base_name + "_temp.dds")
    final_dds = os.path.join(dst_dir, "{0}_{1}.dds".format(base_name, tex_type))
    if os.path.exists(final_dds):
        os.remove(final_dds)
    os.rename(generated_dds, final_dds)
    os.remove(temp_tga)

    return final_dds
