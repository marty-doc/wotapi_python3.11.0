================================================================================
BIGWORLD PRIMITIVES_PROCESSED TOOLKIT (PYTHON 2.7)
================================================================================

Содержимое архива:
1. 01_BigWorld_Reference_and_Chat.md
   Полный текст нашей беседы и справочник по типам значений BigWorld (.def,
   PackedSection, .primitives_processed, BPVT, BPVS, BSP2, Havok).

2. 02_inspect_primitives.py
   Анализатор и детектор секций. Разбивает .primitives_processed по секциям,
   распознает известные форматы, декодирует примеры данных и выполняет
   эвристический + Hex анализ для любых неизвестных секций, сохраняя подробный
   отчет в текстовый файл (.txt).
   Запуск:
     python 02_inspect_primitives.py model.primitives_processed report.txt

3. 03_export_primitives_json.py
   Полный экспорт содержимого всех секций (вершины, нормали, UV, веса костей,
   индексы, группы материалов, а также сырые секции в Base64) в структурированный
   JSON. Опционально извлекает каждую секцию в отдельный .bin файл.
   Запуск:
     python 03_export_primitives_json.py model.primitives_processed model.json raw_bins/

4. 04_export_primitives_to_obj.py
   Прямой конвертер 3D-геометрии из .primitives_processed (поддерживает BPVT и
   классические форматы) в стандартный Wavefront .OBJ с разбивкой по группам
   материалов (Primitive Groups), UV-координатами и нормалями (учитывает
   перевод из левосторонней системы координат BigWorld в правостороннюю OBJ).
   Запуск:
     python 04_export_primitives_to_obj.py model.primitives_processed model.obj
================================================================================
