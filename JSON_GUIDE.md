# 💾 JSON ДҮН ЭКСПОРТ ГҮЙЦЭТГЭЛИЙН ГҮЙД

## ✨ ШИН ОНЦЛОГ: JSON ДЭМЖЛЭГ

Та сайтаас **хөндлөн огтлолын мэдээлэл** болон **тооцооны үр дүнг** JSON форматаар **татаж авах** боломжтой!

---

## 📊 JSON ЭКСПОРТЫН БҮТЭЦ

### 1️⃣ СЕЧЕНИЕ JSON (Section Data)

```json
{
  "section_info": {
    "type": "rectangular_column",
    "unit": "cm",
    "timestamp": "2024-05-12T16:20:00"
  },
  "dimensions": {
    "width": 40,
    "height": 40,
    "area_cm2": 1600,
    "perimeter": 160
  },
  "concrete": {
    "type": "reinforced_concrete",
    "strength_MPa": 30,
    "cover_cm": 3
  },
  "reinforcement": {
    "main_bars": {
      "area_cm2": 12,
      "diameter_mm": 12,
      "estimated_count": 4,
      "positions": [
        {"x": 3, "y": 3, "label": "corner_1"},
        {"x": 37, "y": 3, "label": "corner_2"},
        {"x": 3, "y": 37, "label": "corner_3"},
        {"x": 37, "y": 37, "label": "corner_4"}
      ]
    },
    "links": {
      "type": "spiral_reinforcement",
      "spacing_cm": 10,
      "steel_grade": 400
    }
  },
  "calculated_properties": {
    "reinforcement_ratio_percent": 0.75,
    "concrete_area_cm2": 1369,
    "protected_zone_cm": 3
  }
}
```

---

### 2️⃣ ҮЗҮҮЛЭЛТҮҮДИЙН JSON (Results Data)

```json
{
  "calculation_metadata": {
    "timestamp": "2024-05-12T16:20:00",
    "book_reference": "Bubnov V.M., Karpov A.S. - Fire Resistance (2008)",
    "unit_system": "SI (kN, MPa)"
  },
  "input_parameters": {
    "column": {
      "width_cm": 40,
      "height_cm": 40,
      "material_grade": "C30"
    },
    "reinforcement": {
      "area_cm2": 12,
      "steel_grade": "A400",
      "yield_strength_MPa": 400
    },
    "fire_condition": {
      "max_temperature_C": 300,
      "load_case": "axial_compression"
    }
  },
  "calculated_results": {
    "strength_coefficients": {
      "concrete_temperature_coefficient_kc": 0.95,
      "steel_temperature_coefficient_ks": 0.8
    },
    "effective_strengths": {
      "concrete_effective_fc_MPa": 28.5,
      "steel_effective_fy_MPa": 320
    },
    "capacity": {
      "concrete_resistance_kN": 456.0,
      "steel_resistance_kN": 38.4,
      "total_resistance_kN": 494.4,
      "design_capacity_kN": 420.24
    },
    "reduction_factor": 0.85
  }
}
```

---

### 3️⃣ БҮХЭЛ МЭДЭЭЛЭЛ JSON (Complete Data)

```json
{
  "section": { ... },
  "calculation_results": { ... },
  "metadata": {
    "created_at": "2024-05-12T16:20:00",
    "language": "mn",
    "application": "Reinforced Concrete Fire Resistance Calculator"
  }
}
```

---

## 🎯 JSON ЭКСПОРТЫГ АШИГЛАХ

### Алхам 1: Сайтаа нээнэ
```bash
streamlit run app_with_json.py
```

### Алхам 2: Параметр оруулна
- **Таб 1**: Оруулах өгөгдөл
- Өргөн, өндөр, материал, арматура оруулна
- Температур сонгоно

### Алхам 3: JSON таб дарна
- **Таб 6**: 💾 JSON Өгөгдөл
- 3 төрлийн JSON ятарч байна

### Алхам 4: JSON татаж авна
```
📥 Сечение JSON татаж авах
📥 Үр дүнгийн JSON татаж авах
📥 Бүхэл мэдээлэл JSON татаж авах
```

---

## 📥 ТАТАЖ АВСАН ФАЙЛЫН ЖИШ

### Файлын нэр
```
section_40x40cm.json
results_40x40cm_T300.json
complete_data_40x40cm_T300.json
```

### Файлын хэмжээ
```
Сечение JSON: ~1-2 KB
Үр дүнгийн JSON: ~2-3 KB
Бүхэл мэдээлэл: ~3-5 KB
```

---

## 💻 JSON ДЫ АШИГЛАЖ

### Excel / Google Sheets дээр
```bash
# JSON-ээс CSV болгож шинэ хүснэгт үүсгэх
python json_to_csv.py results_40x40cm_T300.json
```

### Python дээр уншиж ашиглаж
```python
import json

# JSON файлыг нээх
with open('results_40x40cm_T300.json', 'r') as f:
    data = json.load(f)

# Үр дүн авах
capacity = data['calculation_results']['capacity']['design_capacity_kN']
print(f"Даацын хүч: {capacity} кН")
```

### JavaScript дээр
```javascript
// JSON татаж авсан
fetch('results_40x40cm_T300.json')
  .then(response => response.json())
  .then(data => {
    const capacity = data.calculation_results.capacity.design_capacity_kN;
    console.log(`Capacity: ${capacity} kN`);
  });
```

---

## 🗂️ JSON-ИЙ ДАВУУ ТАЛ

✅ **Өгөгдлийн нэгдэх**
- Бүх мэдээлэл нэг файлд

✅ **Компьютер уудаар уншиж болох**
- Python, JavaScript, Excel дээр уншиж болно

✅ **Интерменеацилаг хүүхэлээр**
- Хөдөлмөрийн програм дээр импорт болно

✅ **Гаргаж авах амар**
- Товч даран татаж авна

✅ **Монгол хэлний дэмжлэг**
- UTF-8 кодлолтоор монгол хэл хадгалагдана

---

## 📊 JSON-ИЙ БҮТЭЦ

```
Complete JSON
├── section
│   ├── section_info (төрөл, цаг)
│   ├── dimensions (өргөн, өндөр, талбай)
│   ├── concrete (марка, защитын зай)
│   ├── reinforcement (арматура, сувгийн параметр)
│   └── calculated_properties (харьцаа, уд)
├── calculation_results
│   ├── calculation_metadata (номын үүдэл)
│   ├── input_parameters (оруулсан параметр)
│   └── calculated_results (даацын хүч, коэффициент)
└── metadata (үүсгэлийн цаг, хэл)
```

---

## 🔄 JSON → CSV → Excel

### JSON-ээс CSV рүү шилжүүлэх

```python
import json
import csv

# JSON нээх
with open('results_40x40cm_T300.json', 'r') as f:
    data = json.load(f)

# CSV үүсгэх
with open('results.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    
    # Гарчиг
    writer.writerow(['Parameter', 'Value', 'Unit'])
    
    # Үгүүллэл
    capacity = data['calculation_results']['capacity']
    writer.writerow(['Concrete Resistance', capacity['concrete_resistance_kN'], 'kN'])
    writer.writerow(['Steel Resistance', capacity['steel_resistance_kN'], 'kN'])
    writer.writerow(['Total Resistance', capacity['total_resistance_kN'], 'kN'])
    writer.writerow(['Design Capacity', capacity['design_capacity_kN'], 'kN'])
```

---

## 🎓 JSON ДЭЭР БАЙРШУУЛАЛТЫН АВУУЛТ

### Asana, Jira, Notion-д хадгалах
```python
# Asana задалсан мэдээлэл
asana_task = {
    "name": f"Column {b}x{h}cm Analysis",
    "description": json.dumps(complete_data, indent=2),
    "custom_fields": {
        "design_capacity": capacity,
        "temperature": max_temp
    }
}
```

### API хүрэвслэн явуулах
```python
import requests

# JSON явуулах
response = requests.post(
    'https://api.example.com/analysis',
    json=complete_data,
    headers={'Content-Type': 'application/json'}
)
```

---

## 📋 ФАЙЛЫН НЭРГҮҮДИЙН ЖИШ

```
section_20x20cm.json          (20×20 см)
section_40x40cm.json          (40×40 см)
section_60x60cm.json          (60×60 см)

results_20x20cm_T100.json     (100°C)
results_40x40cm_T300.json     (300°C)
results_60x60cm_T600.json     (600°C)

complete_data_40x40cm_T300.json (бүхэл)
```

---

## 🔐 JSON-ЫН АЮУЛГҮЙ БАЙДАЛ

✅ **Шифрчилүүлэхгүй** - Энгийн текст
✅ **Баталгаа шаардахгүй** - Хөндөлмөрийн файл
✅ **Хүүхлүүлээр амар** - UTF-8 кодлол
✅ **Backup хийхэд хялбар** - Стандарт формат

---

## 📊 JSON ЭКСПОРТЫН ОНЦЛОГ

| Функц | Статус |
|-------|--------|
| Сечение JSON | ✅ |
| Үр дүнгийн JSON | ✅ |
| Бүхэл мэдээлэл JSON | ✅ |
| Татаж авах товч | ✅ |
| Монгол хэл | ✅ |
| UTF-8 кодлол | ✅ |
| Timestamp | ✅ |
| Номын үүдэл | ✅ |

---

## 🚀 JSON СҮ ГАРЧ АВАХ ЖИШЭЭ

### Монгол хэлээр JSON

```bash
# 1. Сайтаа нээнэ
streamlit run app_with_json.py

# 2. Параметр оруулна
# - Өргөн: 40 см
# - Өндөр: 40 см
# - Бетон: C30
# - Арматура: A400, 12см²
# - Температур: 300°C

# 3. JSON таб дарна

# 4. "📥 Сечение JSON татаж авах" дарна

# 5. section_40x40cm.json татагдана!
```

---

## 💡 JSON АШИГЛАЛТЫН АВУУЛТЫН ЖИШЭЭ

### Үшээ Сайтыг Үүсгэх
```python
import json
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/column/<int:width>/<int:height>')
def get_column(width, height):
    # JSON авах
    with open(f'section_{width}x{height}cm.json', 'r') as f:
        data = json.load(f)
    return jsonify(data)
```

### SQL Database-д хадгалах
```python
import json
import sqlite3

conn = sqlite3.connect('reinforced_concrete.db')
cursor = conn.cursor()

with open('results_40x40cm_T300.json', 'r') as f:
    data = json.load(f)

cursor.execute('''
    INSERT INTO calculations (width, height, temperature, data)
    VALUES (?, ?, ?, ?)
''', (40, 40, 300, json.dumps(data)))

conn.commit()
```

---

## 📈 JSON ФАЙЛЫН ЭРГҮҮЛЭЛТ

```
Сайт дээр тооцоолох
        ↓
JSON үүсгэх (3 версион)
        ↓
Татаж авах товч дарах
        ↓
JSON файл авах
        ↓
Өөрийн программд ашигла
        ↓
Excel, Python, API-д импорт хийх
```

---

## ✅ ШАЛГАЛТЫН ЖАГСААЛТ

- [x] JSON үүсгэлийн функц байгаа
- [x] 3 төрлийн JSON (сечение, үр дүн, бүхэл)
- [x] Татаж авах товч байгаа
- [x] UTF-8 монгол хэл дэмжлэг
- [x] Timestamp авалт
- [x] Номын үүдэл байгаа
- [x] Хангалттай мэдээлэл

---

## 🎉 ТӨГСГӨЛ

**JSON ЭКСПОРТ** функцтай Streamlit сайт идэвхтэй! 🌟

```bash
# Ашиглаж эхлэх
streamlit run app_with_json.py

# JSON авах
1. JSON таб дарна
2. Татаж авах товч дарна
3. JSON файл авна

# Өмнөхөө өөрийн програмд ашигла!
```

---

**Үүсгэсэн**: 2024-05-12  
**Функц**: JSON экспорт (3 төрөл)  
**Файл**: app_with_json.py  
**Дэмжлэг**: Монгол хэл (UTF-8)  
**Кодлол**: JSON, Python, Streamlit  

💾 **JSON ЭКСПОРТ ИДЭВХТЭЙ!** 💾
