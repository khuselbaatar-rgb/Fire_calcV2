import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Rectangle, Circle
import pandas as pd
from datetime import datetime
import json

# ============== STREAMLIT CONFIG ==============
st.set_page_config(
    page_title="Fire Resistance Calculator | Өнөгөө калькулятор | 計算機",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS стайл
st.markdown("""
<style>
    .main { padding: 20px; }
    .header { color: #d32f2f; text-align: center; font-size: 2.5em; font-weight: bold; margin-bottom: 20px; }
    .subheader { color: #1976d2; font-size: 1.5em; font-weight: bold; margin-top: 20px; margin-bottom: 10px; }
    .result-box { background-color: #e3f2fd; padding: 15px; border-radius: 5px; border-left: 4px solid #1976d2; margin: 10px 0; }
    .warning-box { background-color: #fff3e0; padding: 15px; border-radius: 5px; border-left: 4px solid #f57c00; margin: 10px 0; }
    .success-box { background-color: #e8f5e9; padding: 15px; border-radius: 5px; border-left: 4px solid #388e3c; margin: 10px 0; }
    .json-box { background-color: #f5f5f5; padding: 15px; border-radius: 5px; border-left: 4px solid #424242; margin: 10px 0; font-family: monospace; }
</style>
""", unsafe_allow_html=True)

# ============== ХЭЛНИЙ СИСТЕМЭ ==============
if 'language' not in st.session_state:
    st.session_state.language = "mn"

translations = {
    "title": {
        "mn": "🔥 ТӨМӨР БЕТОН КОЛОННЫ ГАЛЫН ЭСЭРГҮҮЦЛИЙН ТООЦООЛУУР",
        "ru": "🔥 КАЛЬКУЛЯТОР ОГНЕСТОЙКОСТИ ЖЕЛЕЗОБЕТОННЫХ КОЛОНН",
        "en": "🔥 REINFORCED CONCRETE COLUMN FIRE RESISTANCE CALCULATOR"
    },
    "note": {
        "mn": "**Санамж**: Энэ аппликейшн В.М. Бубнов ба А.С. Карпов нарын номын томьёо ашигладаг.",
        "ru": "**Примечание**: Приложение использует формулы из книги В.М. Бубнова и А.С. Карпова.",
        "en": "**Note**: Application uses formulas from the book by V.M. Bubnov and A.S. Karpov."
    },
    "lang_select": {
        "mn": "🌐 Хэлийг сонгоно",
        "ru": "🌐 Выберите язык",
        "en": "🌐 Select Language"
    },
    "tab_input": {
        "mn": "📋 Оруулах Өгөгдөл",
        "ru": "📋 Входные данные",
        "en": "📋 Input Data"
    },
    "tab_calc": {
        "mn": "📊 Тооцоо & Үр Дүн",
        "ru": "📊 Расчеты и результаты",
        "en": "📊 Calculations & Results"
    },
    "tab_section": {
        "mn": "📐 Сечение",
        "ru": "📐 Сечение",
        "en": "📐 Cross-Section"
    },
    "tab_graphs": {
        "mn": "📈 Графикууд",
        "ru": "📈 Графики",
        "en": "📈 Graphs"
    },
    "tab_info": {
        "mn": "📚 Мэдээлэл",
        "ru": "📚 Информация",
        "en": "📚 Information"
    },
    "tab_json": {
        "mn": "💾 JSON Өгөгдөл",
        "ru": "💾 JSON Данные",
        "en": "💾 JSON Data"
    },
    "width": {
        "mn": "Өргөн (см)",
        "ru": "Ширина (см)",
        "en": "Width (cm)"
    },
    "height": {
        "mn": "Өндөр (см)",
        "ru": "Высота (см)",
        "en": "Height (cm)"
    },
    "cover": {
        "mn": "Защитын зай (см)",
        "ru": "Защитный слой (см)",
        "en": "Cover (cm)"
    },
    "concrete_strength": {
        "mn": "Бетоны бат бөхөө fc (МПа)",
        "ru": "Прочность бетона fc (МПа)",
        "en": "Concrete strength fc (MPa)"
    },
    "steel_strength": {
        "mn": "Арматурын бат бөхөө fy (МПа)",
        "ru": "Прочность арматуры fy (МПа)",
        "en": "Steel strength fy (MPa)"
    },
    "rebar_area": {
        "mn": "Арматурын талбай (см²)",
        "ru": "Площадь арматуры (см²)",
        "en": "Reinforcement area (cm²)"
    },
    "rebar_diameter": {
        "mn": "Арматурын диаметр (мм)",
        "ru": "Диаметр арматуры (мм)",
        "en": "Rebar diameter (mm)"
    },
    "link_spacing": {
        "mn": "Сувгийн алга (см)",
        "ru": "Шаг хомутов (см)",
        "en": "Link spacing (cm)"
    },
    "max_temperature": {
        "mn": "Дээд температур (°C)",
        "ru": "Максимальная температура (°C)",
        "en": "Maximum temperature (°C)"
    },
    "load_type": {
        "mn": "Ачааллын төрөл",
        "ru": "Тип нагрузки",
        "en": "Load type"
    },
    "axial": {
        "mn": "1️⃣ Яндан ачаалал",
        "ru": "1️⃣ Осевая нагрузка",
        "en": "1️⃣ Axial loading"
    },
    "shear": {
        "mn": "2️⃣ Хөндлөн ачаалал",
        "ru": "2️⃣ Поперечная нагрузка",
        "en": "2️⃣ Shear loading"
    },
    "eccentric": {
        "mn": "3️⃣ Гүйтэлтэй ачаалал",
        "ru": "3️⃣ Эксцентричная нагрузка",
        "en": "3️⃣ Eccentric loading"
    },
    "calc_results": {
        "mn": "Тооцооны Үр Дүн",
        "ru": "Результаты расчетов",
        "en": "Calculation Results"
    },
    "section_title": {
        "mn": "📐 Хөндлөн Огтлолын Бүтэц",
        "ru": "📐 Структура поперечного сечения",
        "en": "📐 Cross-Section Structure"
    },
    "export_json": {
        "mn": "📥 JSON-ээр татаж авах",
        "ru": "📥 Скачать JSON",
        "en": "📥 Download JSON"
    },
    "json_section_data": {
        "mn": "Сечение Мэдээлэл (JSON)",
        "ru": "Данные Сечения (JSON)",
        "en": "Section Data (JSON)"
    },
    "json_results": {
        "mn": "Үр Дүний Мэдээлэл (JSON)",
        "ru": "Результаты Расчетов (JSON)",
        "en": "Calculation Results (JSON)"
    },
    "json_all_data": {
        "mn": "Бүхэл Мэдээлэл (JSON)",
        "ru": "Полные Данные (JSON)",
        "en": "Complete Data (JSON)"
    },
}

def t(key):
    """Орчуулах функц"""
    if key in translations and st.session_state.language in translations[key]:
        return translations[key][st.session_state.language]
    return key

# ============== ХЭЛНИЙ СОНГОЛТ ==============
st.markdown(f"<h3>{t('lang_select')}</h3>", unsafe_allow_html=True)
col_lang1, col_lang2, col_lang3 = st.columns(3)

with col_lang1:
    if st.button("🇲🇳 Монгол", key="mn_btn", use_container_width=True):
        st.session_state.language = "mn"
        st.rerun()

with col_lang2:
    if st.button("🇷🇺 Русский", key="ru_btn", use_container_width=True):
        st.session_state.language = "ru"
        st.rerun()

with col_lang3:
    if st.button("🇬🇧 English", key="en_btn", use_container_width=True):
        st.session_state.language = "en"
        st.rerun()

st.markdown("---")

# ============== ГҮЙЦЭТГЭЛИЙН ФУНКЦУУД ==============
def calculate_concrete_strength(temp):
    if temp <= 100:
        return 1.0
    elif temp <= 200:
        return 1.0 - (temp - 100) * 0.0005
    elif temp <= 300:
        return 0.95 - (temp - 200) * 0.0015
    elif temp <= 400:
        return 0.80 - (temp - 300) * 0.002
    else:
        return 0.4

def calculate_steel_strength(temp):
    if temp <= 100:
        return 1.0
    elif temp <= 200:
        return 1.0 - (temp - 100) * 0.001
    elif temp <= 300:
        return 0.9 - (temp - 200) * 0.002
    elif temp <= 400:
        return 0.7 - (temp - 300) * 0.003
    elif temp <= 500:
        return 0.4 - (temp - 400) * 0.002
    else:
        return 0.2

def calculate_column_capacity(b, h, fc, fy, As, temp, load_case):
    kc = calculate_concrete_strength(temp)
    ks = calculate_steel_strength(temp)
    
    fc_eff = fc * kc
    fy_eff = fy * ks
    
    Ac = b * h / 100
    As_m2 = As / 10000
    
    Pc = Ac * fc_eff
    Ps = As_m2 * fy_eff
    Pn = Pc + Ps
    
    if load_case == 1:
        reduction_factor = 0.85
    elif load_case == 2:
        reduction_factor = 0.75
    else:
        reduction_factor = 0.65
    
    Pd = Pn * reduction_factor
    
    return {
        'Pc': Pc, 'Ps': Ps, 'Pn': Pn, 'Pd': Pd,
        'kc': kc, 'ks': ks, 'fc_eff': fc_eff, 'fy_eff': fy_eff
    }

def generate_section_json(b, h, As, cover, d_bar, fc, fy, s_links):
    """JSON формат дахь хөндлөн огтлолын мэдээлэл үүсгэх"""
    section_data = {
        "section_info": {
            "type": "rectangular_column",
            "unit": "cm",
            "timestamp": datetime.now().isoformat()
        },
        "dimensions": {
            "width": b,
            "height": h,
            "area_cm2": b * h,
            "perimeter": 2 * (b + h)
        },
        "concrete": {
            "type": "reinforced_concrete",
            "strength_MPa": fc,
            "cover_cm": cover
        },
        "reinforcement": {
            "main_bars": {
                "area_cm2": As,
                "diameter_mm": d_bar,
                "estimated_count": max(4, int(As / 3.14)),
                "positions": [
                    {"x": cover, "y": cover, "label": "corner_1"},
                    {"x": b - cover, "y": cover, "label": "corner_2"},
                    {"x": cover, "y": h - cover, "label": "corner_3"},
                    {"x": b - cover, "y": h - cover, "label": "corner_4"}
                ]
            },
            "links": {
                "type": "spiral_reinforcement",
                "spacing_cm": s_links,
                "steel_grade": fy
            }
        },
        "calculated_properties": {
            "reinforcement_ratio_percent": round(As / (b * h) * 100, 2),
            "concrete_area_cm2": round((b - 2*cover) * (h - 2*cover), 2),
            "protected_zone_cm": cover
        }
    }
    return section_data

def generate_results_json(b, h, fc, fy, As, max_temp, load_case, result):
    """JSON формат дахь тооцооны үр дүн"""
    results_data = {
        "calculation_metadata": {
            "timestamp": datetime.now().isoformat(),
            "book_reference": "Bubnov V.M., Karpov A.S. - Fire Resistance of RC Structures (2008)",
            "unit_system": "SI (kN, MPa)"
        },
        "input_parameters": {
            "column": {
                "width_cm": b,
                "height_cm": h,
                "material_grade": f"C{fc}"
            },
            "reinforcement": {
                "area_cm2": As,
                "steel_grade": f"A{fy}",
                "yield_strength_MPa": fy
            },
            "fire_condition": {
                "max_temperature_C": max_temp,
                "load_case": {
                    1: "axial_compression",
                    2: "shear_loading",
                    3: "eccentric_loading"
                }[load_case]
            }
        },
        "calculated_results": {
            "strength_coefficients": {
                "concrete_temperature_coefficient_kc": round(result['kc'], 4),
                "steel_temperature_coefficient_ks": round(result['ks'], 4)
            },
            "effective_strengths": {
                "concrete_effective_fc_MPa": round(result['fc_eff'], 2),
                "steel_effective_fy_MPa": round(result['fy_eff'], 2)
            },
            "capacity": {
                "concrete_resistance_kN": round(result['Pc'], 2),
                "steel_resistance_kN": round(result['Ps'], 2),
                "total_resistance_kN": round(result['Pn'], 2),
                "design_capacity_kN": round(result['Pd'], 2)
            },
            "reduction_factor": {
                1: 0.85,
                2: 0.75,
                3: 0.65
            }[load_case]
        }
    }
    return results_data

def plot_column_section(b, h, As, cover, d_bar):
    fig, ax = plt.subplots(1, 1, figsize=(10, 12))
    
    rect = Rectangle((0, 0), b, h, linewidth=3, edgecolor='black', facecolor='#d3d3d3', alpha=0.6)
    ax.add_patch(rect)
    
    num_bars = max(4, int(As / 3.14))
    corner_positions = [
        (cover, cover),
        (b - cover, cover),
        (cover, h - cover),
        (b - cover, h - cover)
    ]
    
    for i, (x, y) in enumerate(corner_positions):
        circle = Circle((x, y), d_bar/2, color='red', alpha=0.8, edgecolor='darkred', linewidth=2)
        ax.add_patch(circle)
    
    if num_bars > 4:
        spacing = (b - 2 * cover) / (num_bars - 4 + 1)
        for i in range(1, num_bars - 4 + 1):
            x = cover + spacing * i
            circle = Circle((x, cover), d_bar/2.2, color='red', alpha=0.7, edgecolor='darkred', linewidth=1.5)
            ax.add_patch(circle)
            circle = Circle((x, h - cover), d_bar/2.2, color='red', alpha=0.7, edgecolor='darkred', linewidth=1.5)
            ax.add_patch(circle)
    
    num_links = int(h / 10)
    link_spacing = h / (num_links + 1)
    
    for i in range(1, num_links + 1):
        y = link_spacing * i
        ax.plot([cover*1.2, b - cover*1.2], [y, y], 'b-', linewidth=1.2, alpha=0.6)
        ax.plot([cover*1.2, b - cover*1.2], [y+0.3, y+0.3], 'b-', linewidth=0.8, alpha=0.3)
    
    ax.annotate('', xy=(b, -1), xytext=(0, -1),
                arrowprops=dict(arrowstyle='<->', color='black', lw=2))
    ax.text(b/2, -1.8, f'b = {b} см', ha='center', fontsize=12, fontweight='bold')
    
    ax.annotate('', xy=(-1, h), xytext=(-1, 0),
                arrowprops=dict(arrowstyle='<->', color='black', lw=2))
    ax.text(-2.5, h/2, f'h = {h} см', rotation=90, va='center', fontsize=12, fontweight='bold')
    
    ax.set_xlim(-4, b + 3)
    ax.set_ylim(-3, h + 3)
    ax.set_aspect('equal')
    ax.set_xlabel('Width (см)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Height (см)', fontsize=12, fontweight='bold')
    ax.set_title('Column Cross-Section', fontsize=14, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.2, linestyle=':')
    ax.set_facecolor('#f9f9f9')
    
    plt.tight_layout()
    return fig

def plot_temperature_effect():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    temps = np.linspace(0, 600, 100)
    concrete_factors = [calculate_concrete_strength(t) for t in temps]
    steel_factors = [calculate_steel_strength(t) for t in temps]
    
    ax1.plot(temps, concrete_factors, 'b-', linewidth=2.5)
    ax1.fill_between(temps, concrete_factors, alpha=0.3)
    ax1.set_xlabel('Temperature (°C)', fontsize=12)
    ax1.set_ylabel('Strength Coefficient', fontsize=12)
    ax1.set_title('Concrete Strength vs Temperature', fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim([0, 1.1])
    
    ax2.plot(temps, steel_factors, 'r-', linewidth=2.5)
    ax2.fill_between(temps, steel_factors, alpha=0.3, color='red')
    ax2.set_xlabel('Temperature (°C)', fontsize=12)
    ax2.set_ylabel('Strength Coefficient', fontsize=12)
    ax2.set_title('Steel Strength vs Temperature', fontsize=13, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim([0, 1.1])
    
    plt.tight_layout()
    return fig

def plot_capacity_vs_temperature(b, h, fc, fy, As, load_case):
    temps = np.linspace(20, 600, 50)
    capacities = []
    
    for temp in temps:
        result = calculate_column_capacity(b, h, fc, fy, As, temp, load_case)
        capacities.append(result['Pd'])
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(temps, capacities, 'g-', linewidth=3, marker='o', markersize=6)
    ax.fill_between(temps, capacities, alpha=0.3, color='green')
    ax.set_xlabel('Temperature (°C)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Design Capacity (kN)', fontsize=12, fontweight='bold')
    ax.set_title('Column Capacity vs Temperature', fontsize=13, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig

# ============== MAIN INTERFACE ==============
st.markdown(f'<div class="header">{t("title")}</div>', unsafe_allow_html=True)
st.markdown(t("note"))

# Таб үүсгэх
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    t("tab_input"),
    t("tab_calc"),
    t("tab_section"),
    t("tab_graphs"),
    t("tab_info"),
    t("tab_json")
])

# ============== TAB 1: INPUT ==============
with tab1:
    st.markdown(f'<div class="subheader">{t("width")} & {t("height")}</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        b = st.number_input(t("width"), min_value=20, max_value=100, value=40, step=5)
    with col2:
        h = st.number_input(t("height"), min_value=20, max_value=100, value=40, step=5)
    with col3:
        cover = st.number_input(t("cover"), min_value=2, max_value=10, value=3, step=1)
    
    st.markdown(f'<div class="subheader">Материал</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        fc = st.number_input(t("concrete_strength"), min_value=20, max_value=50, value=30, step=5)
    with col2:
        fy = st.number_input(t("steel_strength"), min_value=300, max_value=500, value=400, step=50)
    
    st.markdown(f'<div class="subheader">Арматура</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        As = st.number_input(t("rebar_area"), min_value=4, max_value=50, value=12, step=1)
    with col2:
        d_bar = st.number_input(t("rebar_diameter"), min_value=8, max_value=32, value=12, step=2)
    with col3:
        s_links = st.number_input(t("link_spacing"), min_value=5, max_value=30, value=10, step=2)
    
    st.markdown(f'<div class="subheader">Галын нөхцөл</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        max_temp = st.slider(t("max_temperature"), 20, 600, 300, step=20)
    with col2:
        load_case = st.selectbox(
            t("load_type"),
            options=[1, 2, 3],
            format_func=lambda x: {1: t("axial"), 2: t("shear"), 3: t("eccentric")}[x]
        )

# ============== TAB 2: RESULTS ==============
with tab2:
    st.markdown(f'<div class="subheader">{t("calc_results")}</div>', unsafe_allow_html=True)
    
    result = calculate_column_capacity(b, h, fc, fy, As, max_temp, load_case)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Бетон (кН)", f"{result['Pc']:.2f}", delta=f"fc_eff = {result['fc_eff']:.1f} MPa")
    with col2:
        st.metric("Арматура (кН)", f"{result['Ps']:.2f}", delta=f"fy_eff = {result['fy_eff']:.1f} MPa")
    with col3:
        st.metric("Нийт (кН)", f"{result['Pn']:.2f}")
    with col4:
        st.metric("Даац (кН)", f"{result['Pd']:.2f}", delta=f"φ = {[0.85, 0.75, 0.65][load_case-1]}")

# ============== TAB 3: SECTION ==============
with tab3:
    st.markdown(f'<div class="subheader">{t("section_title")}</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        fig_section = plot_column_section(b, h, As, cover, d_bar)
        st.pyplot(fig_section)
    with col2:
        st.markdown("### 📏 Параметр")
        st.write(f"**Өргөн**: {b} см")
        st.write(f"**Өндөр**: {h} см")
        st.write(f"**Талбай**: {b*h} см²")
        st.write(f"**Арматура**: {As} см²")
        st.write(f"**Диаметр**: {d_bar} мм")

# ============== TAB 4: GRAPHS ==============
with tab4:
    st.markdown(f'<div class="subheader">Температурын Нөлөө</div>', unsafe_allow_html=True)
    fig_temp = plot_temperature_effect()
    st.pyplot(fig_temp)
    
    st.markdown(f'<div class="subheader">Даацын Хүч vs Температур</div>', unsafe_allow_html=True)
    fig_capacity = plot_capacity_vs_temperature(b, h, fc, fy, As, load_case)
    st.pyplot(fig_capacity)

# ============== TAB 5: INFO ==============
with tab5:
    st.markdown("""
    ### 📚 Номын мэдээлэл
    **Гарчиг**: Огнестойкость железобетонных конструкций
    **Зохиолчид**: В.М. Бубнов, А.С. Карпов
    **Хэвлүүлсэн**: 2008, Москва
    """)

# ============== TAB 6: JSON ==============
with tab6:
    st.markdown(f'<div class="subheader">💾 JSON Өгөгдөл Экспорт</div>', unsafe_allow_html=True)
    
    # Сечение мэдээлэл JSON
    section_json = generate_section_json(b, h, As, cover, d_bar, fc, fy, s_links)
    st.markdown(f'<div class="json-box"><h4>{t("json_section_data")}</h4>', unsafe_allow_html=True)
    st.json(section_json)
    
    # JSON-ээр татаж авах (сечение)
    section_json_str = json.dumps(section_json, indent=2, ensure_ascii=False)
    st.download_button(
        label="📥 Сечение JSON татаж авах",
        data=section_json_str,
        file_name=f"section_{b}x{h}cm.json",
        mime="application/json"
    )
    
    st.markdown("---")
    
    # Тооцооны үр дүн JSON
    results_json = generate_results_json(b, h, fc, fy, As, max_temp, load_case, result)
    st.markdown(f'<div class="json-box"><h4>{t("json_results")}</h4>', unsafe_allow_html=True)
    st.json(results_json)
    
    # JSON-ээр татаж авах (үр дүн)
    results_json_str = json.dumps(results_json, indent=2, ensure_ascii=False)
    st.download_button(
        label="📥 Үр дүнгийн JSON татаж авах",
        data=results_json_str,
        file_name=f"results_{b}x{h}cm_T{max_temp}.json",
        mime="application/json"
    )
    
    st.markdown("---")
    
    # Бүхэл мэдээлэл JSON
    complete_data = {
        "section": section_json,
        "calculation_results": results_json,
        "metadata": {
            "created_at": datetime.now().isoformat(),
            "language": st.session_state.language,
            "application": "Reinforced Concrete Fire Resistance Calculator"
        }
    }
    
    st.markdown(f'<div class="json-box"><h4>{t("json_all_data")}</h4>', unsafe_allow_html=True)
    st.json(complete_data)
    
    # JSON-ээр татаж авах (бүхэл)
    complete_json_str = json.dumps(complete_data, indent=2, ensure_ascii=False)
    st.download_button(
        label="📥 Бүхэл мэдээлэл JSON татаж авах",
        data=complete_json_str,
        file_name=f"complete_data_{b}x{h}cm_T{max_temp}.json",
        mime="application/json"
    )

# Footer
st.markdown("---")
footer_text = f"© 2024 Reinforced Concrete Fire Resistance Calculator | {datetime.now().strftime('%Y-%m-%d')}"
st.markdown(f'<div style="text-align: center; color: #666; font-size: 0.9em;"><p>{footer_text}</p></div>', 
            unsafe_allow_html=True)
