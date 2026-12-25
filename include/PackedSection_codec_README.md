# PackedSection_codec.py

This is a single-file, standard-library-only Python implementation of the
BigWorld PackedSection v0 binary format. It is independent from World of Tanks,
the BigWorld runtime, GUI code, resource extensions, and extension-specific
Workers. The optional file API uses only Python's standard filesystem and mmap
modules. Copy this file into another Python project and import it directly.

## Requirements

- Python 3.10 or newer.
- No third-party packages.

## Minimal use

```python
from PackedSection_codec import PackedSectionCodec

codec = PackedSectionCodec()

if codec.detect(data):
    document = codec.decode(data)
    rebuilt = codec.encode(document, mode="preserve")
    assert rebuilt == data
```

The codec accepts bytes, bytearray, and other bytes-like objects. It does not
infer resource extensions. For large files, `decode_file(path, use_mmap=True)`
maps the source read-only and avoids copying the complete resource into a
second in-memory buffer. Call `document.close()` when finished, or use the
document as a context manager. `document.materialize()` converts mapped views
to owned bytes while keeping the document usable.

## Document model

- `PackedSectionDocument` retains the version, string table, record layout,
  root node, trailing bytes, and original source bytes.
- `PackedNode` retains each section/scalar node's type and exact raw payload.
- Child order, duplicate child names, duplicate string-table entries,
  unknown type IDs, encrypted blob bytes, and trailing bytes are retained.
- Scalar values are not decrypted or normalized by the codec.

## Encoding modes

- `preserve`: returns the original byte stream if the decoded document has
  not changed. After edits, it rebuilds while retaining the existing string
  table order and duplicate entries, appending names when needed.
- `canonical`: rebuilds a sorted, unique string table and uses the BigWorld
  logical child-record layout.

## Binary compatibility profiles

The C++ `ChildRecord` is physically `DataPos+KeyPos`, but the file stream
is not a sequence of direct `IH` records. The first `DataPos` stores the
section's own descriptor; each following `DataPos` stores the preceding
child's end/type descriptor. The resulting logical child record is `HI`:
16-bit key index followed by 32-bit end/type descriptor.

Use an explicit profile when the engine family/build is known:

- `WOT_CLIENT_PROFILE` (`wot_client`): logical `HI`, signed 16-bit child
  counts and key indices. Verified against the repository's original
  `cylinder1.model` fixture.
- `BIGWORLD_2_0_1_PROFILE` (`bigworld_2_0_1`): logical `HI`, signed
  fields, with the 0x9C key found in the source variant.
- `BIGWORLD_2_0_1_SHIPPED_PROFILE`: logical `HI`, signed fields and the
  0xC9 key reported for shipped binaries.
- `WOT_14_4_1_PROFILE` (`wot_14_4_1`): logical `HI` with the 0xC9
  encrypted-blob key.
- `LEGACY_IH_COMPAT_PROFILE`: retained only for compatibility with older
  experimental files/tools; it is not the standard BigWorld wire layout.
- `WOT_U16_COMPAT_PROFILE`: unsigned-field compatibility for tools that
  model the indices/counts as uint16 rather than the engine's int16 types.

Example:

```python
from include.PackedSection_codec import (
    PackedSectionCodec, WOT_CLIENT_PROFILE,
)

codec = PackedSectionCodec()
document = codec.decode(data, profile=WOT_CLIENT_PROFILE)
rebuilt = codec.encode(document, mode="preserve")
assert rebuilt == data
```

Without a profile, the existing signed-layout auto-detection remains available
for backward compatibility. The codec does not silently guess an encryption
key. Use `decrypt_encrypted_blob(data, profile=...)` or pass an explicit
one-byte `key`; encrypted payloads remain untouched by ordinary decode and
encode operations.

## Scalar semantics

- `TYPE_BLOB` is raw binary data. `scalar_to_text()` defaults to the
  Base64 representation used by BigWorld's `DataSection::asString()`; pass
  `blob_format="hex"` for a reversible `0x...` diagnostic representation.
  `scalar_from_text()` reverses either representation.
- `TYPE_BOOL` follows BigWorld `asBool()`: every non-empty payload is true.
- `decode_integer_cast()` models signed compact INT decoding followed by a
  requested C++ signed/unsigned integer cast.
- A 48-byte `TYPE_FLOAT` payload is a Matrix34 (four Vector3 rows).
  `decode_matrix34()` and `encode_matrix34()` expose that structure;
  `PackedNode.is_matrix34`, `matrix34_rows()`, `count_children()`,
  `open_child()`, and `find_child()` expose virtual rows without inserting
  synthetic children into the stored binary tree.
- `PackedNode` also exposes typed convenience accessors
  (`as_bool/int/uint/int64/float/vector2/vector3/vector4/matrix34/blob`)
  for inspecting stored values and common XML-style fallbacks. These are
  read-only projections; they never rewrite the original payload.
- `decode_scalar()` and `encode_scalar()` handle typed scalar payloads.
  `scalar_to_text()` and `scalar_from_text()` provide reversible display/edit
  forms for supported scalar types.
- `infer_scalar_from_text()` conservatively infers BOOL, canonical INT,
  canonical Base64 BLOB, or STRING. FLOAT inference is opt-in and requires
  the caller's exact engine-compatible formatter, avoiding lossy guesses.
- A four-row XML-style Matrix34 section can be checked with
  `PackedNode.is_matrix34_section` and explicitly collapsed with
  `to_matrix34_value()`; the original section is not mutated.

The codec currently decodes PackedSection version 0. It preserves raw payloads
for all 4-bit type IDs, including types it does not semantically interpret.
Unknown versions are rejected by default; `allow_unknown_version=True`
allows structural inspection, but does not claim full compatibility.

## Public API

- `PackedSectionCodec.detect(data)`
- `PackedSectionCodec.inspect(data)`
- `PackedSectionCodec.decode(data, layout="auto", profile=None)`
- `PackedSectionCodec.decode_file(path, use_mmap=True, profile=None)`
- `PackedSectionCodec.encode(document, mode="preserve")`
- `PackedSectionCodec.validate(document)`
- `PackedSectionDocument.to_dict()` / `from_dict(mapping)`
- Module helpers: `is_packed_section(data)`, `decode(data, profile=None)`,
  `decode_file(path, use_mmap=True, profile=None)`, `encode(document)`,
  and `encode_to(document, writer)`.
- Typed helpers: `decode_scalar()`, `encode_scalar()`,
  `decode_integer_cast()`, `decode_matrix34()`, `encode_matrix34()`,
  `decrypt_encrypted_blob()`, and `encrypt_encrypted_blob()`.

## Lossless XML Worker editing

The XML Worker exposes an editable `typed_document` sidecar when decoding a
PackedSection resource. Edit this tree rather than editing only its rendered
XML text when the result must be encoded back to PackedSection.

- Child nodes are represented as an ordered list, so repeated tag names remain
  distinct. Matching is by list position and occurrence, not by a unique tag
  dictionary.
- Existing scalar nodes retain `type_id`, `raw_base64`, and
  `original_value`. If their displayed value is unchanged, the original
  payload bytes are reused exactly, including non-canonical integer, boolean,
  float, blob, and unknown-type payloads.
- Changed values are encoded using the node's existing type. Encrypted blobs
  and unknown scalar types remain non-editable unless their raw payload is
  explicitly preserved.
- New child nodes may use `name_index=None`; the Worker appends the name to
  the existing string table. Renaming an existing node appends or reuses a
  matching name without changing the old table entry used by other nodes.
  Existing indices and duplicate string-table entries are retained.
- Removing or reordering list entries is supported and does not collapse
  duplicate tags.
- A 48-byte FLOAT Matrix34 exposes editable `matrix34_rows` (four rows of
  three floats). Unchanged rows reuse the original 48 bytes; edited rows are
  repacked as the same FLOAT type. The shared typed adapter provides this
  behavior to XML, MODEL, and VISUAL_PROCESSED Workers.
- The original binary stream is returned unchanged when the typed sidecar has
  not been edited. Text-only edits to the rendered XML are intentionally not
  treated as a safe PackedSection edit path.

The generic codec remains independent of XML parsing and Worker-specific
semantics. This sidecar is an adapter-layer editing model, not a new binary
format.

The resource Workers in the parent project are adapters. They are not imported
by this module and are not required to use the codec.
