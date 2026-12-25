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


def _portable_package_source(package_source):
    """Return a useful package label without leaking a machine-specific path."""
    value = str(package_source).replace("\\", "/")
    parts = [part for part in value.split("/") if part]
    lowered = [part.lower() for part in parts]
    for index in range(len(lowered) - 1):
        if lowered[index:index + 2] == ["res", "packages"]:
            return "client:res/packages/" + "/".join(parts[index + 2:])
    name = parts[-1] if parts else "unknown.pkg"
    return "external-package:" + name


def normalize_decompiled_python27_source(source):
    """Remove uncompyle6's synthetic final module-level return only."""
    lines = source.splitlines()
    last = len(lines) - 1
    while last >= 0 and not lines[last].strip():
        last -= 1
    removed = False
    if (last >= 0 and lines[last].strip() == "return" and
            not lines[last].startswith((" ", "\t"))):
        del lines[last]
        removed = True
    return "\n".join(lines).rstrip() + "\n", removed


def validate_python27_source(source):
    """Parse client source using the legacy grammar, never Python 3 compile()."""
    try:
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            from lib2to3 import pygram, pytree
            from lib2to3.pgen2 import driver
        parser = driver.Driver(pygram.python_grammar, convert=pytree.convert)
        parser.parse_string(source if source.endswith("\n") else source + "\n")
        return {"valid": True, "validator": "lib2to3-python-grammar", "error": None}
    except Exception as exc:
        return {"valid": False, "validator": "lib2to3-python-grammar",
                "error": "%s: %s" % (type(exc).__name__, exc)}


def package_member_project_path(package_path, member_path):
    """Return the complete virtual path stored inside a package.

    Package names and internal directory names are independent. Preserve
    every path component exactly as it appears inside the package.
    """
    unused, normalized = _safe_relative_path(member_path)
    return normalized


def install_package_member(res_root, package_source, member_path, source,
                           overwrite=False, project_path=None):
    """Atomically extract one package member under its project-relative path.

    member_path records the path inside the archive. project_path optionally
    supplies a normalized destination path when the archive has a redundant
    top-level directory matching the package name.
    """
    root = Path(res_root).resolve()
    relative, normalized = _safe_relative_path(member_path)
    project_relative, project_normalized = _safe_relative_path(
        project_path if project_path is not None else member_path)
    root.mkdir(parents=True, exist_ok=True)
    target = (root / project_relative).resolve()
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
        "project_path": project_normalized,
        "source_kind": "package_member",
        "package_source": _portable_package_source(package_source),
        "member_path": normalized,
        "size": int(target.stat().st_size),
        "sha256": digest,
        "extracted_at": int(time.time()),
        "status": "extracted"
    }
    with manifest.open("a", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    return {"path": str(target), "relative_path": project_normalized,
            "member_path": normalized,
            "size": row["size"], "sha256": digest}


def _format_xml_four_spaces(data):
    """Format BigWorld DataSection XML using four-space nesting.

    Leaf elements stay on one line. Elements containing child sections become
    blocks. A parent's scalar text, when present together with child sections,
    stays immediately after its opening tag; a line break then separates the
    nested sections. xml:space="preserve" disables formatting in that subtree.
    The XML declaration is deliberately omitted from the output.
    """
    import io
    import xml.etree.ElementTree as ET

    # ElementTree normally discards namespace declarations and may rename
    # prefixes. Register the original prefixes and retain declarations that
    # are present in the source but not referenced by expanded element/attr
    # names, so BigWorld-specific declarations such as xmlref survive.
    namespace_map = []
    for unused_event, namespace in ET.iterparse(
            io.BytesIO(data), events=("start-ns",)):
        prefix, uri = namespace
        namespace_map.append((prefix, uri))
        if prefix not in ("xml", "xmlns"):
            ET.register_namespace(prefix, uri)

    root = ET.fromstring(data)

    def namespace_is_used(uri):
        for node in root.iter():
            if isinstance(node.tag, str) and node.tag.startswith("{%s}" % uri):
                return True
            for attribute_name in node.attrib:
                if attribute_name.startswith("{%s}" % uri):
                    return True
        return False

    for prefix, uri in namespace_map:
        if prefix in ("xml", "xmlns") or namespace_is_used(uri):
            continue
        declaration = "xmlns" if not prefix else "xmlns:" + prefix
        root.set(declaration, uri)

    def format_element(element, depth, inherited_preserve=False):
        space = element.attrib.get(
            "{http://www.w3.org/XML/1998/namespace}space")
        preserve = inherited_preserve
        if space == "preserve":
            preserve = True
        elif space == "default":
            preserve = False

        children = list(element)
        if not children or preserve:
            return

        child_indent = "\n" + "    " * (depth + 1)
        closing_indent = "\n" + "    " * depth

        # Format descendants first, then assemble the parent block.
        for child in children:
            format_element(child, depth + 1, preserve)

        # BigWorld DataSection can contain scalar text and child sections in
        # the same element. Keep the scalar immediately after the opening tag.
        if element.text is not None and element.text.strip():
            element.text = element.text + child_indent
        else:
            element.text = child_indent

        for child in children:
            tail = child.tail
            if tail is not None and tail.strip():
                # Meaningful inter-section text is not indentation.
                continue
            child.tail = child_indent
        if children[-1].tail is None or not children[-1].tail.strip():
            children[-1].tail = closing_indent

    format_element(root, 0)
    return ET.tostring(root, encoding="utf-8", xml_declaration=False)

PACKED_SECTION_MAGIC = 0x62A14E45


def decode_packed_section_bytes(data, root_name="root"):
    """Decode the BigWorld PackedSection v0 representation to plain XML."""
    import struct
    import xml.etree.ElementTree as ET

    def fail(message):
        raise ValueError("PackedSection decode failed: " + message)

    if len(data) < 5 or struct.unpack("<I", data[:4])[0] != PACKED_SECTION_MAGIC:
        return None
    version = data[4]
    if version != 0:
        fail("unsupported version %d" % version)

    pos = 5
    names = []
    while True:
        if pos >= len(data):
            fail("string table terminator is missing")
        end = data.find(b"\x00", pos)
        if end < 0:
            fail("truncated string table")
        if end == pos:
            pos += 1
            break
        try:
            names.append(data[pos:end].decode("utf-8", "strict"))
        except UnicodeDecodeError as exc:
            fail("invalid UTF-8 in string table: %s" % exc)
        pos = end + 1

    def scalar(value_type, raw):
        if value_type == 1:
            return raw.decode("utf-8", "strict")
        if value_type == 2:
            formats = {0: None, 1: "<b", 2: "<h", 4: "<i", 8: "<q"}
            if len(raw) not in formats:
                fail("invalid integer size %d" % len(raw))
            return "0" if not raw else str(struct.unpack(formats[len(raw)], raw)[0])
        if value_type == 3:
            if not raw or len(raw) % 4:
                fail("invalid float payload")
            values = struct.unpack("<" + "f" * (len(raw) // 4), raw)
            return " ".join("%.9g" % value for value in values)
        if value_type == 4:
            if len(raw) not in (0, 1):
                fail("invalid boolean payload")
            return "true" if raw and raw[0] else "false"
        if value_type == 5:
            import base64
            return base64.b64encode(raw).decode("ascii")
        if value_type == 6:
            fail("encrypted value is unsupported")
        fail("unknown scalar type %d" % value_type)

    def parse_node(offset, limit, tag, depth):
        if depth > 256 or offset < 0 or offset + 6 > limit:
            fail("invalid node boundary or excessive nesting")
        child_count, descriptor = struct.unpack("<HI", data[offset:offset + 6])
        own_length = descriptor & 0x0fffffff
        own_type = descriptor >> 28
        records_start = offset + 6
        records_end = records_start + child_count * 6
        if records_end > limit or own_length > limit - records_end:
            fail("node payload exceeds boundary")
        element = ET.Element(tag)
        if own_length:
            element.text = scalar(own_type, data[records_end:records_end + own_length])
        cursor = records_end + own_length
        payload_base = records_end
        for index in range(child_count):
            record = records_start + index * 6
            name_index, child_descriptor = struct.unpack("<HI", data[record:record + 6])
            child_end = payload_base + (child_descriptor & 0x0fffffff)
            child_type = child_descriptor >> 28
            if name_index >= len(names) or child_end < cursor or child_end > limit:
                fail("invalid child name index or offset")
            if child_type == 0:
                child, consumed = parse_node(cursor, child_end, names[name_index], depth + 1)
                if consumed != child_end:
                    fail("nested section length mismatch")
            else:
                child_name = names[name_index]
                child_value = scalar(child_type, data[cursor:child_end])
                # PackedSection stores namespace declarations as scalar
                # entries. They are XML namespace attributes, not DataSection
                # child elements; emitting them as tags creates unbound-prefix
                # parse errors for names such as xmlref.
                if child_name == "xmlns" or child_name.startswith("xmlns:"):
                    element.set(child_name, child_value)
                    cursor = child_end
                    continue
                child = ET.Element(child_name)
                child.text = child_value
            element.append(child)
            cursor = child_end
        return element, cursor

    root, consumed = parse_node(pos, len(data), root_name, 0)
    if consumed != len(data):
        fail("unexpected trailing bytes")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def decode_packed_resource(path, res_root, overwrite=False):
    """Decode an exported PackedSection resource.

    For .xml resources, the validated decoded XML is first written to a
    sibling *_dec.xml file and then atomically replaces the exported file.
    The temporary sibling is removed by the replacement. Other PackedSection
    resource types retain the historical sibling-output behavior.
    """
    path = Path(path).resolve()
    root = Path(res_root).resolve()
    if not _inside(root, path) or not path.is_file():
        raise ValueError("Decode input must be an existing file inside project res/")
    raw = path.read_bytes()
    decoded = decode_packed_section_bytes(raw)
    if decoded is None:
        return {
            "decoded": False,
            "path": str(path),
            "reason": "not_packed_section"
        }

    ET = __import__("xml.etree.ElementTree", fromlist=["ElementTree"])
    # Parse before touching any destination. A malformed result must never
    # replace the successfully exported source bytes.
    ET.fromstring(decoded)
    if path.suffix.lower() == ".xml":
        decoded = _format_xml_four_spaces(decoded)
        # Validate the formatted representation before it can replace the
        # exported source copy.
        ET.fromstring(decoded)

    decoded_name = path.stem + "_dec" + path.suffix
    decoded_path = path.with_name(decoded_name)
    replace_exported_xml = path.suffix.lower() == ".xml"
    if decoded_path.exists() and not overwrite:
        raise FileExistsError(
            "Decoded destination already exists: %s" % decoded_path)

    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_decoded_", suffix=".tmp", dir=str(path.parent))
    temporary = Path(temporary_name)
    published_decoded = False
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(decoded)
            stream.flush()
            os.fsync(stream.fileno())

        # Validate the bytes actually staged on disk, not only the in-memory
        # decoder result. This catches incomplete writes before publication.
        ET.parse(str(temporary))
        if replace_exported_xml:
            # Publish the required intermediate sibling, then atomically
            # replace the exported XML with it. os.replace consumes *_dec.xml.
            if decoded_path.exists():
                if not overwrite:
                    raise FileExistsError(
                        "Decoded destination already exists: %s" % decoded_path)
                decoded_path.unlink()
            os.replace(str(temporary), str(decoded_path))
            published_decoded = True
            os.replace(str(decoded_path), str(path))
            final_path = path
            decoded_project_path = path.relative_to(root).as_posix()
        else:
            if decoded_path.exists() and not overwrite:
                raise FileExistsError(
                    "Decoded destination already exists: %s" % decoded_path)
            os.replace(str(temporary), str(decoded_path))
            published_decoded = True
            final_path = decoded_path
            decoded_project_path = decoded_path.relative_to(root).as_posix()
    except Exception:
        for leftover in (temporary, decoded_path):
            try:
                if leftover.exists() and leftover != path and (
                        leftover == temporary or published_decoded):
                    leftover.unlink()
            except OSError:
                pass
        raise

    relative_source = path.relative_to(root).as_posix()
    manifest = root / "_source_manifest.jsonl"
    row = {
        "source_kind": "decoded_package_member",
        "source_project_path": relative_source,
        "decoded_project_path": decoded_project_path,
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "decoded_sha256": _sha256_file(final_path),
        "size": int(final_path.stat().st_size),
        "decoded_at": int(time.time()),
        "decoder": "PackedSection-v0",
        "in_place_replacement": bool(replace_exported_xml),
        "temporary_dec_file_removed": bool(replace_exported_xml)
    }
    with manifest.open("a", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    return {
        "decoded": True,
        "path": str(final_path),
        "source_path": str(path),
        "size": int(final_path.stat().st_size),
        "replaced_exported_xml": bool(replace_exported_xml),
        "temporary_dec_path": None if replace_exported_xml else str(decoded_path)
    }


def decompile_pyc_resource(path, res_root, overwrite=False):
    """Decompile one Python 2.7/other supported .pyc using uncompyle6.

    The original bytecode is retained. Source is written atomically as a
    sibling .py file and never replaces an existing source file.
    """
    import io

    path = Path(path).resolve()
    root = Path(res_root).resolve()
    if not _inside(root, path) or not path.is_file():
        raise ValueError("Decompile input must be an existing file inside project res/")
    if path.suffix.lower() not in (".pyc", ".pyo"):
        return {"decompiled": False, "path": str(path),
                "reason": "not_python_bytecode"}

    output_path = path.with_suffix(".py")
    if output_path.exists() and not overwrite:
        raise FileExistsError(
            "Decompiled source destination already exists: %s" % output_path)

    try:
        from uncompyle6 import decompile_file
    except ImportError as exc:
        raise RuntimeError(
            "uncompyle6 is not installed in the Python 3.11 environment "
            "running WoT API Browser.") from exc

    buffer = io.StringIO()
    try:
        decompile_file(str(path), buffer)
    except Exception as exc:
        raise RuntimeError("uncompyle6 could not decompile %s: %s" %
                           (path.name, exc)) from exc
    source = buffer.getvalue()
    if not source.strip():
        raise RuntimeError("uncompyle6 returned empty source for %s" % path.name)

    source, module_return_removed = normalize_decompiled_python27_source(source)
    validation = validate_python27_source(source)

    fd, temporary_name = tempfile.mkstemp(
        prefix=".wot_decompiled_", suffix=".tmp", dir=str(path.parent))
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as stream:
            stream.write(source)
            if not source.endswith("\n"):
                stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        if output_path.exists() and not overwrite:
            raise FileExistsError(
                "Decompiled source destination already exists: %s" % output_path)
        os.replace(str(temporary), str(output_path))
    except Exception:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise

    relative_source = path.relative_to(root).as_posix()
    relative_output = output_path.relative_to(root).as_posix()
    manifest = root / "_source_manifest.jsonl"
    row = {
        "source_kind": "decompiled_python_bytecode",
        "source_project_path": relative_source,
        "decompiled_project_path": relative_output,
        "source_sha256": _sha256_file(path),
        "decompiled_sha256": _sha256_file(output_path),
        "size": int(output_path.stat().st_size),
        "decompiled_at": int(time.time()),
        "decompiler": "uncompyle6",
        "decompiler_runtime": "Python %d.%d" % (
            __import__("sys").version_info[0],
            __import__("sys").version_info[1]),
        "decompilation_valid": True,
        "module_level_return_removed": module_return_removed,
        "python27_compatible": validation["valid"],
        "python27_validator": validation["validator"],
        "python27_validation_error": validation["error"]
    }
    with manifest.open("a", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    return {
        "decompiled": True,
        "path": str(output_path),
        "source_path": str(path),
        "size": int(output_path.stat().st_size),
        "python27_compatible": validation["valid"],
        "python27_validation_error": validation["error"],
        "module_level_return_removed": module_return_removed
    }


def list_zip_members(package_path):
    """List uncompressed ZIP_STORED members without extracting them.

    WoT .pkg files are treated as ZIP-compatible containers with no compression.
    Non-ZIP packages or compressed members are reported as unsupported.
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
            if info.compress_type != zipfile.ZIP_STORED:
                raise ValueError(
                    "WoT .pkg member is compressed; expected ZIP_STORED: %s" %
                    info.filename)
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
    """Extract only selected ZIP members after a complete safety preflight."""
    package_path = Path(package_path).resolve()
    root = Path(res_root).resolve()
    selected = set(_safe_relative_path(path)[1] for path in member_paths)
    if not selected:
        return []

    with zipfile.ZipFile(str(package_path), "r") as archive:
        matches = {}
        for info in archive.infolist():
            if info.is_dir():
                continue
            _, normalized = _safe_relative_path(info.filename)
            if normalized in selected:
                if info.compress_type != zipfile.ZIP_STORED:
                    raise ValueError(
                        "WoT .pkg member is compressed; expected ZIP_STORED: %s" %
                        normalized)
                if normalized in matches:
                    raise ValueError(
                        "Duplicate package member path: %s" % normalized)
                matches[normalized] = info

        missing = selected.difference(matches)
        if missing:
            raise ValueError(
                "Selected package members were not found: %s" %
                ", ".join(sorted(missing)))

        total_bytes = 0
        destination_keys = set()
        for normalized, info in matches.items():
            if info.file_size > int(max_member_bytes):
                raise ValueError(
                    "Package member exceeds configured size limit: %s" %
                    normalized)
            total_bytes += int(info.file_size)
            if total_bytes > int(max_total_bytes):
                raise ValueError(
                    "Selected package members exceed total extraction limit")
            project_member = package_member_project_path(
                package_path, normalized)
            relative, unused = _safe_relative_path(project_member)
            target = (root / relative).resolve()
            if not _inside(root, target):
                raise ValueError(
                    "Package member escapes project res/: %s" % normalized)
            destination_key = os.path.normcase(str(target))
            if destination_key in destination_keys:
                raise ValueError(
                    "Package members collide at destination: %s" % normalized)
            destination_keys.add(destination_key)
            if target.exists() and not overwrite:
                raise FileExistsError(
                    "Destination already exists: %s" % target)

        results = []
        for normalized in sorted(matches):
            info = matches[normalized]
            with archive.open(info, "r") as source:
                results.append(install_package_member(
                    root, str(package_path), normalized, source,
                    overwrite=overwrite,
                    project_path=package_member_project_path(
                        package_path, normalized)))
    return results
