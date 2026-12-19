# Последний диагностический запуск

- ID: 834fc042fe23462e867c01bcc4a1486d
- Задача: FULL SCAN: ограниченное REPL discovery и сохранение доказательств...
- Статус: error
- Начало (UTC): 2026-12-19T10:04:12.231+00:00
- Завершение (UTC): 2026-12-19T10:07:14.906+00:00
- Длительность: 182.675 сек.
- RSS в начале: None
- RSS в конце: None
- Изменение RSS: None

## Этапы
- repl_probe — STAGE_END — 0.0861 сек.
- evidence_persist — STAGE_END — 0.0012 сек.
- scan_level — STAGE_END — 0.0927 сек.
- repl_probe — STAGE_END — 0.1115 сек.
- evidence_persist — STAGE_END — 0.0179 сек.
- scan_level — STAGE_END — 0.1328 сек.
- native_evidence_persist — STAGE_END — 0.0076 сек.
- native_evidence_persist — STAGE_END — 0.0015 сек.
- native_evidence_persist — STAGE_END — 0.0043 сек.
- native_evidence_persist — STAGE_END — 0.0045 сек.
- native_evidence_persist — STAGE_END — 0.0016 сек.
- native_evidence_persist — STAGE_END — 0.0008 сек.
- repl_probe — STAGE_END — 0.0298 сек.
- evidence_persist — STAGE_END — 0.0025 сек.
- scan_level — STAGE_END — 0.0408 сек.
- repl_probe — STAGE_END — 0.1759 сек.
- evidence_persist — STAGE_END — 0.0086 сек.
- scan_level — STAGE_END — 0.188 сек.
- repl_probe — STAGE_END — 0.1848 сек.
- evidence_persist — STAGE_END — 0.0013 сек.
- scan_level — STAGE_END — 0.1901 сек.
- background_task — STAGE_ERROR — 182.5923 сек.

## Итог

{
  "error_type": "RuntimeError",
  "error": "Knowledge capacity reached for lvl4_python_client: 2 segments x 48000000 bytes. Export or explicitly curate/archive old evidence; no evidence was deleted."
}
