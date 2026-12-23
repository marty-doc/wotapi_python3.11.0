"""Project-local resource workspace and safe package-member extraction.

The installed WoT client is a read-only source. All extracted members are
written below the project's res/ directory while preserving their virtual
paths. This module deliberately does not guess undocumented BigWorld .pkg
container layouts: a format adapter must supply a member stream.
"""
import hashlib
import json
import os
import re
import shutil
import tempfile
import time
import zipfile
from pathlib import Path


def workspace_root(main_file):
    """Return the stable res/ directory beside main.py."""
    return Path(main_file).resolve().parent / "res"


def _safe_relative_path(value):
    text = str(value).replace("\\", "/").strip()
    if not text or "\x00" in text:
        raise ValueError("Empty or invalid package member path")
    if text.startswith("/") or re.match(r"^[A-Za-z]:", text):
        raise ValueError("Absolute package member paths are not allowed")
    parts = [part for part in text.split("/") if part not in ("", ".")]
    if not parts or any(part == ".." for part in parts):
        raise ValueError("Unsafe package member path: %s" % text)
    if any(":" in part for part in parts):
        raise ValueError("Drive or stream syntax is not allowed in member paths")
    return Path(*parts), "/".join(parts)


def _inside(root, path):
    root = os.path.normcase(os.path.realpath(str(root)))
    path = os.path.normcase(os.path.realpath(str(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _sha256_file(path):
    digest = hashlib.sha256()
    with open(str(path), "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def install_package_member(res_root, package_source, member_path, source,
                           overwrite=False):
    """Atomically install one decoded package member under res/member_path.

    source may be bytes or a binary file-like object. Existing files are
    preserved unless overwrite=True is explicitly requested.
    """
    root = Path(res_root).resolve()
    relative, normalized = _safe_relative_path(member_path)
    root.mkdir(parents=True, exist_ok=True)
    target = (root / relative).resolve()
    if not _inside(root, target):
        raise ValueError("Package member escapes project res/")
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and not overwrite:
        raise FileExistsError("Destination already exists: %s" % target)

    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_member_", suffix=".tmp", dir=str(target.parent))
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "wb") as output:
            if isinstance(source, (bytes, bytearray)):
                output.write(source)
            else:
                shutil.copyfileobj(source, output, 1024 * 1024)
            output.flush()
            os.fsync(output.fileno())
        digest = _sha256_file(temporary)
        if target.exists() and not overwrite:
            raise FileExistsError("Destination already exists: %s" % target)
        os.replace(str(temporary), str(target))
    except Exception:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise

    manifest = root / "_source_manifest.jsonl"
    row = {
        "project_path": normalized,
        "source_kind": "package_member",
        "package_source": str(package_source),
        "member_path": normalized,
        "size": int(target.stat().st_size),
        "sha256": digest,
        "extracted_at": int(time.time()),
        "status": "extracted"
    }
    with manifest.open("a", encoding="utf-8", newline="\\n") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\\n")
    return {"path": str(target), "relative_path": normalized,
            "size": row["size"], "sha256": digest}


def list_zip_members(package_path):
    """List members of ZIP-compatible containers without extracting them.

    This is a generic adapter only; it does not imply that WoT .pkg files
    use ZIP. Non-ZIP packages are reported as unsupported.
    """
    package_path = Path(package_path)
    if not zipfile.is_zipfile(str(package_path)):
        raise ValueError(
            "This container is not ZIP-compatible. A verified WoT PKG "
            "reader is required; the source package was not modified.")
    rows = []
    with zipfile.ZipFile(str(package_path), "r") as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            relative, normalized = _safe_relative_path(info.filename)
            rows.append({
                "member_path": normalized,
                "size": int(info.file_size),
                "compressed_size": int(info.compress_size),
                "crc32": "%08x" % (info.CRC & 0xffffffff),
            })
    rows.sort(key=lambda row: row["member_path"].lower())
    return rows


def extract_zip_members(package_path, res_root, member_paths,
                        overwrite=False, max_member_bytes=536870912,
                        max_total_bytes=2147483648):
    """Extract selected ZIP members with path and size validation."""
    package_path = Path(package_path).resolve()
    selected = set(_safe_relative_path(path)[1] for path in member_paths)
    results = []
    total_bytes = 0
    with zipfile.ZipFile(str(package_path), "r") as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            _, normalized = _safe_relative_path(info.filename)
            if normalized not in selected:
                continue
            if info.file_size > int(max_member_bytes):
                raise ValueError("Package member exceeds configured size limit: %s" % normalized)
            total_bytes += int(info.file_size)
            if total_bytes > int(max_total_bytes):
                raise ValueError("Selected package members exceed total extraction limit")
            with archive.open(info, "r") as source:
                results.append(install_package_member(
                    res_root, str(package_path), normalized, source,
                    overwrite=overwrite))
    missing = selected.difference(
        item["relative_path"] for item in results)
    if missing:
        raise ValueError("Selected package members were not found: %s" %
                         ", ".join(sorted(missing)))
    return results
