# PackedSection_codec.py

This is a single-file, standard-library-only Python implementation of the
BigWorld PackedSection v0 binary format. It is intentionally independent from
World of Tanks, the BigWorld runtime, GUI code, resource extensions, and
extension-specific Workers. Copy this file into another Python project and
import it directly.

## Requirements

- Python 3.9 or newer.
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
open files or infer resource extensions.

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

## Binary compatibility notes

BigWorld's logical child-record layout is `<HI`: uint16 string-table index
followed by uint32 end-position/type descriptor. The C++ ChildRecord structure
is physically packed as int32+int16, but its methods read/write the next
record's DataPos field. Treating that physical struct as a direct `<IH`
wire record is incorrect for the standard engine format.

The codec currently decodes PackedSection version 0. It preserves raw payloads
for all 4-bit type IDs, including types it does not semantically interpret.
Unknown versions are rejected by default; `allow_unknown_version=True`
allows structural inspection, but does not claim full compatibility.

## Public API

- `PackedSectionCodec.detect(data)`
- `PackedSectionCodec.inspect(data)`
- `PackedSectionCodec.decode(data, layout="auto")`
- `PackedSectionCodec.encode(document, mode="preserve")`
- `PackedSectionCodec.validate(document)`
- `PackedSectionDocument.to_dict()` / `from_dict(mapping)`
- Module helpers: `is_packed_section(data)`, `decode(data)`, `encode(document)`

The resource Workers in the parent project are adapters. They are not imported
by this module and are not required to use the codec.
