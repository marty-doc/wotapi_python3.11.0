"""Export extracted facts into compact, human-editable per-level JSON files."""
from __future__ import annotations

import datetime as dt
import json
import re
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


def export_readable_knowledge(root, facts, evidence_levels=None, log=lambda _message: None):
    """Write five stable JSON documents; never create one file per symbol."""
    root = Path(root)
    output = root / "knowledge"
    output.mkdir(parents=True, exist_ok=True)
    grouped = {level: {} for level in LEVELS}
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
            key = _slug(subject)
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

Каждый элемент `topics` имеет стабильный `id`, заголовок, описание, краткое резюме, теги, вопросы и атомарные факты. Дополнительные пояснения человека хранятся в `notes`, примеры — в `code_examples`, связи — в `related_ids`.

## Обновление после сканирования

Full Scan обновляет автоматически полученные `facts`, но сохраняет вручную написанные `title`, `description`, `summary`, `tags`, `aliases`, `questions`, `notes`, `code_examples` и `related_ids`. Статьи, созданные вручную и ещё не найденные сканером, также сохраняются.

Исходные доказательства остаются в соответствующих JSONL-файлах уровней. В фактах поле `evidence_ids` связывает вывод с исходными наблюдениями. Уровень достоверности: `verified`, `supported`, `hypothesis` или `unknown`.

## Ограничения хранения

Каждый JSON-файл ограничен 90 000 000 байт (запас относительно предела 99 МБ). Экспорт проверяет размер до атомарной замены файла. Файлы не создаются для каждого символа или модуля.
"""
    readme.write_text(readme_text, encoding="utf-8", newline="\n")
    for path, size, count in written:
        log("KNOWLEDGE JSON: %s topics=%d bytes=%d" % (path, count, size))
    return {"directory": str(output), "files": len(written), "topics": sum(x[2] for x in written)}
