"""Safe local inventory and selective copy of a WoT client tree."""
import hashlib
import json
import os
import shutil
import time
from pathlib import Path


def _category(filename):
    suffix = Path(filename).suffix.lower()
    if suffix in (".exe", ".dll", ".pyd", ".so"):
        return "executable_native"
    if suffix in (".py", ".pyw", ".pyc", ".pyo"):
        return "python"
    if suffix in (".xml", ".json", ".json5", ".yaml", ".yml", ".ini", ".cfg"):
        return "structured_config"
    if suffix in (".as", ".as3", ".swf"):
        return "ui_flash"
    if suffix in (".js", ".html", ".css"):
        return "ui_web"
    if suffix in (".pkg", ".zip", ".wotmod"):
        return "container"
    if suffix in (".dds", ".png", ".jpg", ".jpeg", ".tga", ".bmp"):
        return "image_resource"
    if suffix in (".model", ".visual", ".primitives", ".chunk"):
        return "engine_resource"
    if suffix in (".po", ".mo", ".txt", ".dat", ".bin"):
        return "text_or_data"
    return "other"


def inventory_client_tree(root, max_files=200000):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("Client root is not a directory: %s" % root)
    if int(max_files) < 1:
        raise ValueError("max_files must be positive")
    results = []
    stack = [root]
    while stack:
        directory = stack.pop()
        try:
            with os.scandir(str(directory)) as iterator:
                children = sorted(
                    list(iterator), key=lambda item: item.name.lower())
        except OSError:
            continue
        for item in children:
            try:
                if item.is_symlink():
                    continue
                if item.is_dir(follow_symlinks=False):
                    stack.append(Path(item.path))
                    continue
                if not item.is_file(follow_symlinks=False):
                    continue
                info = item.stat(follow_symlinks=False)
                path = Path(item.path)
                results.append({
                    "relative_path": path.relative_to(root).as_posix(),
                    "name": path.name,
                    "extension": path.suffix.lower(),
                    "category": _category(path.name),
                    "size": int(info.st_size),
                    "mtime": int(info.st_mtime),
                    "source_root": str(root),
                    "source_kind": "local_client_file",
                    "status": "inventoried"
                })
                if len(results) >= int(max_files):
                    return results
            except (OSError, ValueError):
                continue
    results.sort(key=lambda row: row["relative_path"].lower())
    return results


def save_inventory(path, entries):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8", newline="\n") as stream:
        for entry in entries:
            stream.write(json.dumps(
                entry, ensure_ascii=False, sort_keys=True) + "\n")
    temporary.replace(path)
    return str(path)


def _sha256(path):
    digest = hashlib.sha256()
    with open(str(path), "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def copy_selected_client_files(source_root, destination_root, entries):
    source_root = Path(source_root).resolve()
    destination_root = Path(destination_root).resolve()
    if not source_root.is_dir():
        raise ValueError("Client source folder no longer exists")
    destination_root.mkdir(parents=True, exist_ok=True)

    prepared = []
    for entry in entries:
        relative = Path(entry.get("relative_path", ""))
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Unsafe relative client path: %s" % relative)
        lexical_source = source_root / relative
        if lexical_source.is_symlink():
            raise ValueError("Symbolic links are not copied: %s" % relative)
        source = lexical_source.resolve()
        try:
            source.relative_to(source_root)
        except ValueError:
            raise ValueError("Selected file escapes client root")
        if not source.is_file():
            raise ValueError("Selected source is not a regular file: %s" % relative)
        target = (destination_root / relative).resolve()
        try:
            target.relative_to(destination_root)
        except ValueError:
            raise ValueError("Destination escapes project res")
        prepared.append((relative, source, target))

    # Preflight all collisions before writing any file. Existing research files
    # are never silently overwritten by a client intake operation.
    for relative, source, target in prepared:
        if target.exists():
            raise FileExistsError(
                "Destination already exists; preserve it and resolve manually: %s"
                % target)

    copied = []
    manifest_rows = []
    for relative, source, target in prepared:
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(target.name + ".copying")
        shutil.copy2(str(source), str(temporary))
        digest = _sha256(temporary)
        os.replace(str(temporary), str(target))
        manifest_rows.append({
            "relative_path": relative.as_posix(),
            "project_path": target.relative_to(destination_root).as_posix(),
            "size": int(target.stat().st_size),
            "sha256": digest,
            "source_root": str(source_root),
            "source_mtime": int(source.stat().st_mtime),
            "copied_at": int(time.time()),
            "source_kind": "local_client_file",
            "status": "copied"
        })
        copied.append(str(target))

    if manifest_rows:
        manifest = destination_root / "_source_manifest.jsonl"
        with manifest.open("a", encoding="utf-8", newline="\n") as stream:
            for row in manifest_rows:
                stream.write(json.dumps(
                    row, ensure_ascii=False, sort_keys=True) + "\n")
    return copied
