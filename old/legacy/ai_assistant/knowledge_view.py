"""Export extracted facts into compact, human-editable per-level JSON files."""
from __future__ import annotations

import ast
import datetime as dt
import json
import re
import hashlib
from pathlib import Path

SCHEMA_VERSION = "1.0"
FILE_LIMIT_BYTES = 90_000_000
LEVELS = {
    "lvl1_executable": ("Исполняемый файл", "WorldOfTanks.exe, процесс и загрузка клиента."),
    "lvl2_native_engine": ("Нативное ядро и BigWorld", "Нативные модули, классы, методы, свойства и descriptors."),
    "lvl3_python_runtime": ("Встроенный Python runtime", "Версия Python, встроенные модули и возможности интерпретатора."),
    "lvl4_python_client": ("Python-клиент WoT", "Загруженные Python-модули, функции, классы и исходники клиента."),
    "lvl5_data_resources": ("Данные и ресурсы", "Ресурсные системы, форматы данных и игровые файлы."),
}
_SLUG = re.compile(r"[^a-z0-9]+")


def _slug(value):
    return _SLUG.sub("_", str(value or "").lower().replace(".", "_")).strip("_")[:100] or "topic"


def _topic_key(group, value, collided):
    """Return deterministic IDs without merging distinct names that slug alike."""
    value = str(value or "").strip()
    base = _slug(value)

    def hashed_key(name):
        suffix = hashlib.sha256(name.encode("utf-8")).hexdigest()[:12]
        return (base[:87] + "_" + suffix)[:100]

    if base in collided:
        return hashed_key(value)
    existing = group.get(base)
    if existing is None or existing.get("title") == value:
        return base
    # Once a collision is found, move the first topic to its own hashed ID too.
    # Thus IDs do not depend on which observation happened to arrive first.
    first_title = str(existing.get("title", ""))
    first_key = hashed_key(first_title)
    group.pop(base)
    # Keep the document's internal ID in sync with its dictionary key.
    # Otherwise the JSON exporter emits a stale ID for the first topic.
    existing["id"] = first_key
    group[first_key] = existing
    collided.add(base)
    return hashed_key(value)


def _load_document(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(value, dict) and value.get("schema_version") == SCHEMA_VERSION:
            return value
    except (OSError, ValueError, TypeError):
        pass
    return None


def _merge_manual(old, fresh):
    """Keep human-authored fields while replacing only generated facts/evidence."""
    if not isinstance(old, dict):
        return fresh
    result = dict(fresh)
    for key in ("title", "description", "summary", "tags", "aliases",
                "questions", "notes", "code_examples", "related_ids"):
        if key in old:
            result[key] = old[key]
    old_facts = old.get("facts", [])
    fresh_facts = fresh.get("facts", [])
    if isinstance(old_facts, list):
        seen = set()
        merged = []
        for item in old_facts + fresh_facts:
            marker = json.dumps(item, ensure_ascii=False, sort_keys=True)
            if marker not in seen:
                seen.add(marker)
                merged.append(item)
        result["facts"] = merged
    return result


def parse_runtime_observation(level, source, evidence_id, response):
    """Convert a raw REPL transcript into the small, stable export representation."""
    if level not in LEVELS or not isinstance(evidence_id, str):
        return None
    if isinstance(source, str) and source.startswith("module-inspection:"):
        try:
            row = ast.literal_eval(response)
        except (ValueError, SyntaxError, TypeError):
            return None
        if not isinstance(row, dict):
            return None
        module_name = row.get("module", "")
        symbols = row.get("symbols", [])
        if not isinstance(symbols, list):
            symbols = []
        symbols = [name for name in symbols if isinstance(name, str)]
        try:
            symbol_count = max(0, int(row.get("count", len(symbols)) or 0))
        except (ValueError, TypeError, OverflowError):
            symbol_count = len(symbols)
        runtime = {
            "kind": "python_module_inspection",
            "status": str(row.get("status", "unknown")),
            "symbol_count": symbol_count,
            "symbols_preview": symbols[:100],
            "symbols_preview_truncated": len(symbols) > 100,
            "detail_count": len(row.get("details", []))
                if isinstance(row.get("details", []), list) else 0,
            "inspection_depth": str(row.get("inspection_depth", "deep")),
            "evidence_ids": [evidence_id],
        }
        if row.get("inspection_warning"):
            runtime["inspection_warning"] = str(row["inspection_warning"])[:500]
        if row.get("error"):
            runtime["error"] = str(row["error"])[:1000]
    elif isinstance(source, str) and source.startswith("vfs-directory:"):
        try:
            row = json.loads(response)
        except (ValueError, TypeError):
            return None
        if not isinstance(row, dict) or not isinstance(row.get("entries", []), list):
            return None
        directory = str(row.get("directory", "") or "")
        entries = [item for item in row.get("entries", [])
                   if isinstance(item, dict) and item.get("path")]
        runtime = {
            "kind": "vfs_directory_inventory",
            "status": "unavailable" if row.get("error") else "observed",
            "directory": directory,
            "entry_count": len(entries),
            "directory_count": sum(1 for item in entries if item.get("kind") == "directory"),
            "file_count": sum(1 for item in entries if item.get("kind") == "file"),
            "entries_preview": entries[:100],
            "entries_preview_truncated": len(entries) > 100 or bool(row.get("truncated")),
            "evidence_ids": [evidence_id],
        }
        if row.get("error"):
            runtime["error"] = str(row.get("error"))[:1000]
        module_name = "VFS root" if not directory else "VFS: " + directory
    elif isinstance(source, str) and source.startswith("native-module:"):
        try:
            row = json.loads(response)
        except (ValueError, TypeError):
            return None
        if not isinstance(row, dict):
            return None
        module_name = row.get("module", source.split(":", 1)[1])
        symbols = row.get("symbols", [])
        names = []
        if isinstance(symbols, list):
            for item in symbols:
                if isinstance(item, dict) and isinstance(item.get("name"), str):
                    names.append(item["name"])
        runtime = {
            "kind": "native_api_surface",
            "symbol_count": len(symbols) if isinstance(symbols, list) else 0,
            "symbols_preview": names[:100],
            "symbols_preview_truncated": len(names) > 100,
            "evidence_ids": [evidence_id],
        }
    else:
        return None
    if not isinstance(module_name, str) or not module_name.strip():
        return None
    return {"module_name": module_name, "runtime": runtime}


def export_readable_knowledge(root, facts, evidence_levels=None, observations=None, log=lambda _message: None):
    """Write five stable JSON documents; never create one file per symbol."""
    root = Path(root)
    output = root / "knowledge"
    output.mkdir(parents=True, exist_ok=True)
    grouped = {level: {} for level in LEVELS}
    collided_slugs = {level: set() for level in LEVELS}
    for fact in facts:
        if not isinstance(fact, dict):
            continue
        evidence_ids = list(fact.get("evidence_ids", []))
        levels = sorted(set((evidence_levels or {}).get(item) for item in evidence_ids)
                        .intersection(LEVELS))
        if not levels:
            # Facts without resolvable provenance are deliberately not assigned
            # to an arbitrary research level.
            continue
        subject = str(fact.get("subject", "")).strip()
        if not subject:
            continue
        for level in levels:
            key = _topic_key(grouped[level], subject, collided_slugs[level])
            node = grouped[level].setdefault(key, {
                "id": key, "title": subject, "description": "",
                "summary": "", "tags": [], "questions": [], "facts": [],
            })
            node["facts"].append({
                "predicate": str(fact.get("predicate", "")),
                "value": str(fact.get("object", "")),
                "confidence": str(fact.get("confidence", "unknown")),
                "rationale": str(fact.get("rationale", "")),
                "evidence_ids": evidence_ids,
            })

    # Runtime module observations are compact indexes over original REPL
    # evidence. The complete transcripts remain in JSONL and are never copied
    # into these editable documents. Keep a per-topic kind index so repeated
    # observations do not linearly scan an ever-growing list (O(n^2)).
    runtime_indexes = {level: {} for level in LEVELS}
    for observation in observations or []:
        if not isinstance(observation, dict):
            continue
        level = observation.get("level")
        source = observation.get("source", "")
        evidence_id = observation.get("id")
        response = observation.get("response", "")
        if level not in LEVELS or not isinstance(evidence_id, str):
            continue
        parsed = observation.get("_parsed_runtime")
        if not isinstance(parsed, dict):
            parsed = parse_runtime_observation(level, source, evidence_id, response)
        if not isinstance(parsed, dict):
            continue
        module_name = parsed.get("module_name", "")
        runtime = parsed.get("runtime", {})
        if not isinstance(runtime, dict):
            continue
        if not isinstance(module_name, str) or not module_name.strip():
            continue
        key = _topic_key(grouped[level], module_name, collided_slugs[level])
        node = grouped[level].setdefault(key, {
            "id": key, "title": module_name, "description": "",
            "summary": "", "tags": [], "questions": [], "facts": [],
            "runtime_observations": [],
        })
        existing = node.setdefault("runtime_observations", [])
        marker = runtime.get("kind")
        by_kind = runtime_indexes[level].get(key)
        if by_kind is None:
            by_kind = {
                item.get("kind"): item for item in existing
                if isinstance(item, dict)
            }
            runtime_indexes[level][key] = by_kind
        prior = by_kind.get(marker)
        if prior is None:
            existing.append(runtime)
            by_kind[marker] = runtime
        else:
            # A module can be observed more than once (for example, shallow and
            # deep inspection). Keep the union of the bounded symbol previews
            # instead of replacing earlier discoveries with the last response.
            old_symbols = prior.get("symbols_preview", [])
            new_symbols = runtime.get("symbols_preview", [])
            if not isinstance(old_symbols, list):
                old_symbols = []
            if not isinstance(new_symbols, list):
                new_symbols = []
            symbols = list(dict.fromkeys(
                [name for name in old_symbols + new_symbols if isinstance(name, str)]
            ))
            old_ids = prior.get("evidence_ids", [])
            new_ids = runtime.get("evidence_ids", [])
            if not isinstance(old_ids, list):
                old_ids = []
            if not isinstance(new_ids, list):
                new_ids = []
            ids = list(dict.fromkeys(old_ids + new_ids + [evidence_id]))
            try:
                symbol_count = max(int(prior.get("symbol_count", 0) or 0),
                                   int(runtime.get("symbol_count", 0) or 0),
                                   len(symbols))
            except (TypeError, ValueError, OverflowError):
                symbol_count = len(symbols)
            detail_count = max(
                int(prior.get("detail_count", 0) or 0),
                int(runtime.get("detail_count", 0) or 0),
            )
            was_truncated = bool(prior.get("symbols_preview_truncated") or
                                 runtime.get("symbols_preview_truncated"))
            prior.update(runtime)
            prior["symbols_preview"] = symbols[:100]
            prior["symbol_count"] = symbol_count
            prior["symbols_preview_truncated"] = (
                was_truncated or len(symbols) > 100 or symbol_count > len(symbols[:100])
            )
            prior["detail_count"] = detail_count
            prior["evidence_ids"] = ids

    # Build conservative, evidence-linked edges only when a fact's object
    # exactly names another entity in the same level. No fuzzy or inferred
    # target matching is allowed here.
    for level, nodes in grouped.items():
        targets = {}
        for target_id, target in nodes.items():
            title = str(target.get("title", "")).strip().casefold()
            if title:
                targets.setdefault(title, (target_id, target))
            targets.setdefault(str(target_id).casefold(), (target_id, target))
        for node in nodes.values():
            relations = []
            seen_relations = set()
            for fact in node.get("facts", []):
                if not isinstance(fact, dict):
                    continue
                target_text = str(fact.get("value", "")).strip().casefold()
                target = targets.get(target_text)
                if not target or target[0] == node.get("id"):
                    continue
                relation = {
                    "type": str(fact.get("predicate", "related_to")),
                    "target_id": target[0],
                    "target_title": str(target[1].get("title", "")),
                    "confidence": str(fact.get("confidence", "unknown")),
                    "evidence_ids": list(fact.get("evidence_ids", [])),
                }
                marker = json.dumps(relation, ensure_ascii=False, sort_keys=True)
                if marker not in seen_relations:
                    seen_relations.add(marker)
                    relations.append(relation)
            if relations:
                node["relations"] = relations

    written = []
    for level, (title, description) in LEVELS.items():
        path = output / (level + ".json")
        previous = _load_document(path) or {}
        old_topics = {item.get("id"): item for item in previous.get("topics", [])
                      if isinstance(item, dict) and item.get("id")}
        topics = []
        for key in sorted(grouped[level]):
            fresh = grouped[level][key]
            old = old_topics.pop(key, None)
            topics.append(_merge_manual(old, fresh))
        # Keep manually authored topics that have not yet been discovered by a scan.
        topics.extend(old_topics[key] for key in sorted(old_topics))
        document = {
            "schema_version": SCHEMA_VERSION,
            "meta": {
                "level": level,
                "title": previous.get("meta", {}).get("title", title),
                "description": previous.get("meta", {}).get("description", description),
                "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                "generated_by": "WoT API Browser",
                "editing_note": "Можно редактировать title, description, summary, tags, aliases, questions, notes, code_examples и related_ids. Не удаляйте evidence_ids у подтверждённых фактов.",
            },
            "topics": topics,
        }
        payload = json.dumps(document, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
        size = len(payload.encode("utf-8"))
        if size > FILE_LIMIT_BYTES:
            raise RuntimeError("%s exceeds readable JSON limit (%d > %d bytes); export stopped without replacing it."
                               % (path.name, size, FILE_LIMIT_BYTES))
        temp = path.with_name(path.stem + ".tmp.json")
        temp.write_text(payload, encoding="utf-8", newline="\n")
        temp.replace(path)
        written.append((path, size, len(topics)))

    readme = output / "README.md"
    readme_text = """# WoT Knowledge Base

Эта папка содержит редактируемое представление знаний, а не необработанные REPL-логи.

## Файлы

- `lvl1_executable.json` — исполняемый файл и процесс.
- `lvl2_native_engine.json` — BigWorld и нативный движок.
- `lvl3_python_runtime.json` — встроенный Python runtime.
- `lvl4_python_client.json` — Python-клиент и его API.
- `lvl5_data_resources.json` — данные и ресурсы.

## Структура статьи

Каждый элемент `topics` имеет стабильный `id`, заголовок, описание, краткое резюме, теги, вопросы, атомарные факты и (когда доступно) `runtime_observations` — компактный указатель на результаты исследования модулей через REPL. Дополнительные пояснения человека хранятся в `notes`, примеры — в `code_examples`, связи — в `related_ids`.

## Обновление после сканирования

Full Scan обновляет `runtime_observations` из сохранённых ответов REPL и автоматически полученные `facts`, но сохраняет вручную написанные `title`, `description`, `summary`, `tags`, `aliases`, `questions`, `notes`, `code_examples` и `related_ids`. Статьи, созданные вручную и ещё не найденные сканером, также сохраняются.

Исходные доказательства остаются в соответствующих JSONL-файлах уровней. В фактах поле `evidence_ids` связывает вывод с исходными наблюдениями. Уровень достоверности: `verified`, `supported`, `hypothesis` или `unknown`.

## Ограничения хранения

Каждый JSON-файл ограничен 90 000 000 байт (запас относительно предела 99 МБ). Экспорт проверяет размер до атомарной замены файла. Файлы не создаются для каждого символа или модуля.
"""
    readme.write_text(readme_text, encoding="utf-8", newline="\n")
    for path, size, count in written:
        log("KNOWLEDGE JSON: %s topics=%d bytes=%d" % (path, count, size))
    return {"directory": str(output), "files": len(written), "topics": sum(x[2] for x in written)}
