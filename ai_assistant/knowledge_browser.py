"""Human-friendly, read-only tree browser for the shared WoT knowledge JSON.

The browser reads the same five JSON documents produced by knowledge_view.py.
It never modifies knowledge, starts REPL work, or copies raw evidence transcripts.
"""
from __future__ import annotations

import json
import tkinter as tk
from pathlib import Path
from tkinter import ttk

LEVELS = (
    ("lvl1_executable", "1. Исполняемый файл"),
    ("lvl2_native_engine", "2. Нативное ядро и BigWorld"),
    ("lvl3_python_runtime", "3. Встроенный Python runtime"),
    ("lvl4_python_client", "4. Python-клиент WoT"),
    ("lvl5_data_resources", "5. Данные и ресурсы"),
)


def load_knowledge(knowledge_dir):
    """Load valid level documents; report missing/corrupt files without failing."""
    root = Path(knowledge_dir)
    documents = []
    warnings = []
    for level, label in LEVELS:
        path = root / (level + ".json")
        if not path.is_file():
            warnings.append("%s: файл ещё не создан" % label)
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or not isinstance(data.get("topics", []), list):
                raise ValueError("неверная структура документа")
            meta = data.get("meta", {})
            documents.append({
                "level": level,
                "label": str(meta.get("title") or label),
                "description": str(meta.get("description") or ""),
                "topics": [item for item in data.get("topics", [])
                           if isinstance(item, dict) and item.get("id")],
                "path": str(path),
            })
        except (OSError, ValueError, TypeError) as exc:
            warnings.append("%s: %s" % (label, str(exc)))
    return documents, warnings


def _topic_text(topic):
    fields = [topic.get("title", ""), topic.get("description", ""),
              topic.get("summary", ""), topic.get("notes", "")]
    for key in ("aliases", "tags", "questions"):
        value = topic.get(key, [])
        if isinstance(value, list):
            fields.extend(str(item) for item in value)
    for relation in topic.get("relations", []):
        if isinstance(relation, dict):
            fields.extend(str(relation.get(key, "")) for key in
                          ("type", "target_id", "target_title", "confidence"))
    for fact in topic.get("facts", []):
        if isinstance(fact, dict):
            fields.extend(str(fact.get(key, "")) for key in
                          ("predicate", "value", "confidence", "rationale"))
    for observation in topic.get("runtime_observations", []):
        if isinstance(observation, dict):
            fields.extend(str(observation.get(key, "")) for key in
                          ("kind", "status", "inspection_depth"))
            fields.extend(str(x) for x in observation.get("symbols_preview", [])
                          if isinstance(x, str))
            for entry in observation.get("entries_preview", []):
                if isinstance(entry, dict):
                    fields.extend(str(entry.get(key, "")) for key in ("path", "kind", "extension"))
    return " ".join(fields).lower()


def open_knowledge_browser(parent, knowledge_dir):
    """Open a searchable five-level tree and a provenance-aware detail panel."""
    documents, warnings = load_knowledge(knowledge_dir)
    window = tk.Toplevel(parent)
    window.title("WoT — обозреватель базы знаний")
    window.geometry("1120x720")
    window.minsize(780, 480)

    top = ttk.Frame(window, padding=8)
    top.pack(fill="x")
    ttk.Label(top, text="Поиск по всей базе:").pack(side="left")
    query = tk.StringVar()
    entry = ttk.Entry(top, textvariable=query)
    entry.pack(side="left", fill="x", expand=True, padx=8)
    status = tk.StringVar()
    ttk.Label(top, textvariable=status).pack(side="right")

    split = ttk.Panedwindow(window, orient="horizontal")
    split.pack(fill="both", expand=True, padx=8, pady=(0, 8))
    left = ttk.Frame(split)
    right = ttk.Frame(split, padding=(8, 0, 0, 0))
    split.add(left, weight=1)
    split.add(right, weight=2)

    tree = ttk.Treeview(left, show="tree", selectmode="browse")
    tree_scroll = ttk.Scrollbar(left, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=tree_scroll.set)
    tree.pack(side="left", fill="both", expand=True)
    tree_scroll.pack(side="right", fill="y")

    heading = ttk.Label(right, text="Выберите раздел или сущность",
                        font=("Segoe UI", 12, "bold"))
    heading.pack(anchor="w", pady=(4, 6))
    details = tk.Text(right, wrap="word", state="disabled",
                      font=("Segoe UI", 9), padx=8, pady=8)
    detail_scroll = ttk.Scrollbar(right, orient="vertical", command=details.yview)
    details.configure(yscrollcommand=detail_scroll.set)
    details.pack(side="left", fill="both", expand=True)
    detail_scroll.pack(side="right", fill="y")

    nodes = {}
    topic_rows = []
    selected = {"topic": None}

    def write_details(value):
        details.configure(state="normal")
        details.delete("1.0", "end")
        details.insert("1.0", value)
        details.configure(state="disabled")

    def render_topic(topic, document):
        selected["topic"] = topic
        heading.configure(text=str(topic.get("title", "Без названия")))
        lines = [
            "УРОВЕНЬ: " + document["label"],
            "ID: " + str(topic.get("id", "")),
            "",
            str(topic.get("description", "")),
            str(topic.get("summary", "")),
        ]
        tags = topic.get("tags", [])
        if tags:
            lines.extend(("", "ТЕГИ: " + ", ".join(str(x) for x in tags)))
        aliases = topic.get("aliases", [])
        if aliases:
            lines.append("АЛИАСЫ: " + ", ".join(str(x) for x in aliases))
        relations = topic.get("relations", [])
        if relations:
            lines.extend(("", "СВЯЗИ, ПОДТВЕРЖДЁННЫЕ ФАКТАМИ"))
            for relation in relations:
                if not isinstance(relation, dict):
                    continue
                lines.append("%s → %s [%s]" % (
                    relation.get("type", "related_to"),
                    relation.get("target_title", relation.get("target_id", "")),
                    relation.get("confidence", "unknown")))
                lines.append("Целевой ID: " + str(relation.get("target_id", "")))
                ids = relation.get("evidence_ids", [])
                if ids:
                    lines.append("REPL evidence ID: " + ", ".join(str(x) for x in ids))
        facts = topic.get("facts", [])
        if facts:
            lines.extend(("", "ФАКТЫ И ПРОИСХОЖДЕНИЕ"))
            for index, fact in enumerate(facts, 1):
                if not isinstance(fact, dict):
                    continue
                lines.append("")
                lines.append("%d. %s: %s" % (
                    index, fact.get("predicate", "факт"), fact.get("value", "")))
                lines.append("Статус/уверенность: " + str(fact.get("confidence", "unknown")))
                if fact.get("rationale"):
                    lines.append("Пояснение: " + str(fact["rationale"]))
                ids = fact.get("evidence_ids", [])
                if ids:
                    lines.append("REPL evidence ID: " + ", ".join(str(x) for x in ids))
        observations = topic.get("runtime_observations", [])
        if observations:
            lines.extend(("", "НАБЛЮДЕНИЯ REPL"))
            for observation in observations:
                if not isinstance(observation, dict):
                    continue
                lines.append("")
                lines.append("Тип: " + str(observation.get("kind", "unknown")))
                lines.append("Статус: " + str(observation.get("status", "не указан")))
                lines.append("Символов: " + str(observation.get("symbol_count", 0)))
                if observation.get("inspection_depth"):
                    lines.append("Глубина: " + str(observation["inspection_depth"]))
                if observation.get("directory") is not None:
                    lines.append("Каталог VFS: " + str(observation.get("directory") or "<корень>"))
                    lines.append("Записей: %s; папок: %s; файлов: %s" % (
                        observation.get("entry_count", 0), observation.get("directory_count", 0),
                        observation.get("file_count", 0)))
                symbols = observation.get("symbols_preview", [])
                if symbols:
                    lines.append("Обнаруженные имена: " + ", ".join(str(x) for x in symbols))
                entries = observation.get("entries_preview", [])
                if entries:
                    lines.append("Элементы каталога:")
                    for entry in entries:
                        if isinstance(entry, dict):
                            lines.append("  [%s] %s" % (entry.get("kind", "unknown"), entry.get("path", "")))
                if observation.get("symbols_preview_truncated") or observation.get("entries_preview_truncated"):
                    lines.append("Список сокращён; полный transcript хранится в evidence.")
                ids = observation.get("evidence_ids", [])
                if ids:
                    lines.append("REPL evidence ID: " + ", ".join(str(x) for x in ids))
        for field, label in (("questions", "ВОПРОСЫ ДЛЯ ИССЛЕДОВАНИЯ"),
                             ("notes", "ЗАМЕТКИ"), ("code_examples", "ПРИМЕРЫ"),
                             ("related_ids", "СВЯЗАННЫЕ ID")):
            value = topic.get(field)
            if value:
                lines.extend(("", label, json.dumps(value, ensure_ascii=False, indent=2)))
        lines.extend(("", "Исходные JSON и REPL-доказательства не изменяются обозревателем."))
        write_details("\n".join(x for x in lines if x is not None))

    def render_document(document):
        heading.configure(text=document["label"])
        lines = [document["description"], "", "Сущностей: %d" % len(document["topics"]),
                 "Источник: " + document["path"],
                 "", "Выберите сущность в дереве слева, чтобы открыть карточку."]
        write_details("\n".join(lines))

    def refresh(*_):
        needle = query.get().strip().lower()
        children = tree.get_children()
        if children:
            tree.delete(*children)
        nodes.clear()
        topic_rows.clear()
        visible = 0
        for document in documents:
            matching = [topic for topic in document["topics"]
                        if not needle or needle in _topic_text(topic)]
            if needle and not matching:
                continue
            level_id = tree.insert("", "end", text="%s (%d)" %
                                   (document["label"], len(matching)), open=True)
            nodes[level_id] = ("document", document)
            for topic in sorted(matching, key=lambda item: str(item.get("title", "")).lower()):
                title = str(topic.get("title", topic.get("id", "Без названия")))
                topic_id = tree.insert(level_id, "end", text=title)
                nodes[topic_id] = ("topic", topic, document)
                topic_rows.append(topic_id)
                visible += 1
        status.set("%d сущностей" % visible)
        if warnings:
            status.set("%d сущностей • %d предупреждений" % (visible, len(warnings)))

    def on_select(_event=None):
        selection = tree.selection()
        if not selection:
            return
        item = nodes.get(selection[0])
        if not item:
            return
        if item[0] == "document":
            render_document(item[1])
        else:
            render_topic(item[1], item[2])

    tree.bind("<<TreeviewSelect>>", on_select)
    query.trace_add("write", refresh)
    if warnings:
        write_details("База знаний ещё не полностью сформирована.\n\n" +
                      "\n".join(warnings) +
                      "\n\nЗапустите обычный анализ/экспорт после накопления REPL-доказательств.")
    else:
        write_details("Загружены пять разделов базы знаний.\nВыберите сущность в дереве или введите запрос.")
    refresh()
    entry.focus_set()
    return window
