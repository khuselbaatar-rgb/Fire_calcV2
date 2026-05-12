import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Rectangle, Circle
import pandas as pd
from datetime import datetime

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
    .lang-buttons { display: flex; gap: 10px; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)

# ============== ХЭЛНИЙ СИСТЕМЭ ==============
if 'language' not in st.session_state:
    st.session_state.language = "mn"

translations = {
    # ЭХЛЭЛИЙН ХҮҮХЭЛ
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
    
    # ТАБЫН НЭРҮҮД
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
    
    # ПАРАМЕТРҮҮД
    "column_params": {
        "mn": "Колонны Параметр",
        "ru": "Параметры колонны",
        "en": "Column Parameters"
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
    "material_params": {
        "mn": "Материалын Параметр",
        "ru": "Параметры материала",
        "en": "Material Parameters"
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
    "reinforcement": {
        "mn": "Арматура",
        "ru": "Арматура",
        "en": "Reinforcement"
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
    "fire_conditions": {
        "mn": "Галын Нөхцөл",
        "ru": "Условия пожара",
        "en": "Fire Conditions"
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
    
    # ҮЗҮҮЛЭЛТҮҮД
    "calc_results": {
        "mn": "Тооцооны Үр Дүн",
        "ru": "Результаты расчетов",
        "en": "Calculation Results"
    },
    "concrete_resistance": {
        "mn": "Бетоны Эсэргүүцэл",
        "ru": "Сопротивление бетона",
        "en": "Concrete Resistance"
    },
    "steel_resistance": {
        "mn": "Арматурын Эсэргүүцэл",
        "ru": "Сопротивление арматуры",
        "en": "Steel Resistance"
    },
    "total_resistance": {
        "mn": "Нийт Эсэргүүцэл",
        "ru": "Полное сопротивление",
        "en": "Total Resistance"
    },
    "design_capacity": {
        "mn": "Даацын Хүч",
        "ru": "Несущая способность",
        "en": "Design Capacity"
    },
    "detailed_params": {
        "mn": "⚙️ Дутуу Параметр",
        "ru": "⚙️ Подробные параметры",
        "en": "⚙️ Detailed Parameters"
    },
    "cross_section": {
        "mn": "Хөндлөн огтлол",
        "ru": "Поперечное сечение",
        "en": "Cross-section"
    },
    "rebar_ratio": {
        "mn": "Арматурын харьцаа",
        "ru": "Процент армирования",
        "en": "Reinforcement ratio"
    },
    "concrete_coeff": {
        "mn": "Бетоны коэфф",
        "ru": "Коэффициент бетона",
        "en": "Concrete coeff"
    },
    "steel_coeff": {
        "mn": "Арматурын коэфф",
        "ru": "Коэффициент арматуры",
        "en": "Steel coeff"
    },
    "effective_fc": {
        "mn": "Эффектив fc",
        "ru": "Эффективное fc",
        "en": "Effective fc"
    },
    "effective_fy": {
        "mn": "Эффектив fy",
        "ru": "Эффективное fy",
        "en": "Effective fy"
    },
    "applied_load": {
        "mn": "Хэрэглэсэн ачаалал (кН)",
        "ru": "Приложенная нагрузка (кН)",
        "en": "Applied load (kN)"
    },
    "load_check": {
        "mn": "Ачаалал Шалгалт",
        "ru": "Проверка нагрузки",
        "en": "Load Check"
    },
    "approved": {
        "mn": "✅ ЗӨВШӨӨРӨГДӨНӨ",
        "ru": "✅ ОДОБРЕНО",
        "en": "✅ APPROVED"
    },
    "not_approved": {
        "mn": "⚠️ ЗӨВШӨӨРӨГДӨХГҮЙ",
        "ru": "⚠️ НЕ ОДОБРЕНО",
        "en": "⚠️ NOT APPROVED"
    },
    "safety_coeff": {
        "mn": "Аюулгүй байдлын коэффициент",
        "ru": "Коэффициент безопасности",
        "en": "Safety coefficient"
    },
    "deficit": {
        "mn": "Дутагдал",
        "ru": "Дефицит",
        "en": "Deficit"
    },
    
    # СЕЧЕНИЕ
    "section_title": {
        "mn": "📐 Хөндлөн Огтлолын Бүтэц",
        "ru": "📐 Структура поперечного сечения",
        "en": "📐 Cross-Section Structure"
    },
    "parameters": {
        "mn": "📏 Параметр",
        "ru": "📏 Параметры",
        "en": "📏 Parameters"
    },
    
    # ГРАФИКҮҮД
    "temp_effect": {
        "mn": "Температурын Нөлөө",
        "ru": "Влияние температуры",
        "en": "Temperature Effect"
    },
    "capacity_vs_temp": {
        "mn": "Даацын Хүч vs Температур",
        "ru": "Несущая способность vs Температура",
        "en": "Capacity vs Temperature"
    },
    "data_table": {
        "mn": "Өгөгдлийн Хүснэгт",
        "ru": "Таблица данных",
        "en": "Data Table"
    },
    
    # МЭДЭЭЛЭЛ
    "book_info": {
        "mn": "Номын Мэдээлэл",
        "ru": "Информация о книге",
        "en": "Book Information"
    },
    "tech_info": {
        "mn": "Аппликейшны Техник",
        "ru": "Технологическая информация",
        "en": "Technical Information"
    },
    "formulas": {
        "mn": "Тооцооны Томьёо",
        "ru": "Формулы расчета",
        "en": "Calculation Formulas"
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
    
    ax1.plot(temps, concrete_factors, 'b-', linewidth=2.5, label='Concrete')
    ax1.fill_between(temps, concrete_factors, alpha=0.3)
    ax1.set_xlabel('Temperature (°C)', fontsize=12)
    ax1.set_ylabel('Strength Coefficient', fontsize=12)
    ax1.set_title('Concrete Strength vs Temperature', fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim([0, 1.1])
    
    ax2.plot(temps, steel_factors, 'r-', linewidth=2.5, label='Steel')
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
    ax.set_title(f'Column Capacity vs Temperature', fontsize=13, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig

# ============== MAIN INTERFACE ==============
st.markdown(f'<div class="header">{t("title")}</div>', unsafe_allow_html=True)
st.markdown(t("note"))

# Таб үүсгэх
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    t("tab_input"),
    t("tab_calc"),
    t("tab_section"),
    t("tab_graphs"),
    t("tab_info")
])

# ============== TAB 1: INPUT ==============
with tab1:
    st.markdown(f'<div class="subheader">{t("column_params")}</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        b = st.number_input(t("width"), min_value=20, max_value=100, value=40, step=5)
    with col2:
        h = st.number_input(t("height"), min_value=20, max_value=100, value=40, step=5)
    with col3:
        cover = st.number_input(t("cover"), min_value=2, max_value=10, value=3, step=1)
    
    st.markdown(f'<div class="subheader">{t("material_params")}</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        fc = st.number_input(t("concrete_strength"), min_value=20, max_value=50, value=30, step=5)
    with col2:
        fy = st.number_input(t("steel_strength"), min_value=300, max_value=500, value=400, step=50)
    
    st.markdown(f'<div class="subheader">{t("reinforcement")}</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        As = st.number_input(t("rebar_area"), min_value=4, max_value=50, value=12, step=1)
    with col2:
        d_bar = st.number_input(t("rebar_diameter"), min_value=8, max_value=32, value=12, step=2)
    with col3:
        s_links = st.number_input(t("link_spacing"), min_value=5, max_value=30, value=10, step=2)
    
    st.markdown(f'<div class="subheader">{t("fire_conditions")}</div>', unsafe_allow_html=True)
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
        st.metric(t("concrete_resistance"), f"{result['Pc']:.2f} kN", delta=f"fc_eff = {result['fc_eff']:.1f} MPa")
    with col2:
        st.metric(t("steel_resistance"), f"{result['Ps']:.2f} kN", delta=f"fy_eff = {result['fy_eff']:.1f} MPa")
    with col3:
        st.metric(t("total_resistance"), f"{result['Pn']:.2f} kN")
    with col4:
        st.metric(t("design_capacity"), f"{result['Pd']:.2f} kN", delta=f"φ = {[0.85, 0.75, 0.65][load_case-1]}")
    
    st.markdown(f'<div class="result-box"><h4>{t("detailed_params")}</h4>', unsafe_allow_html=True)
    
    param_col1, param_col2, param_col3 = st.columns(3)
    with param_col1:
        st.write(f"**{t('cross_section')}**: {b} × {h} см = {b*h} см²")
        st.write(f"**{t('rebar_ratio')}**: {As/(b*h)*100:.2f}%")
        st.write(f"**{t('cover')}**: {cover} см")
    with param_col2:
        st.write(f"**{t('concrete_coeff')}**: {result['kc']:.3f}")
        st.write(f"**{t('steel_coeff')}**: {result['ks']:.3f}")
        st.write(f"**Temperature**: {max_temp}°C")
    with param_col3:
        st.write(f"**{t('effective_fc')}**: {result['fc_eff']:.2f} МПа")
        st.write(f"**{t('effective_fy')}**: {result['fy_eff']:.2f} МПа")
        st.write(f"**Link spacing**: {s_links} см")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown(f'<div class="subheader">{t("load_check")}</div>', unsafe_allow_html=True)
    applied_load = st.number_input(t("applied_load"), min_value=0, max_value=5000, value=500, step=50)
    
    if applied_load <= result['Pd']:
        st.markdown(f"""
        <div class="success-box">
        <h4>{t("approved")}</h4>
        <p>{t("applied_load")}: <strong>{applied_load:.2f} kN</strong></p>
        <p>{t("design_capacity")}: <strong>{result['Pd']:.2f} kN</strong></p>
        <p>{t("safety_coeff")}: <strong>{result['Pd']/applied_load:.2f}</strong></p>
        </div>
        """, unsafe_allow_html=True)
    else:
        deficit = applied_load - result['Pd']
        st.markdown(f"""
        <div class="warning-box">
        <h4>{t("not_approved")}</h4>
        <p>{t("applied_load")}: <strong>{applied_load:.2f} kN</strong></p>
        <p>{t("design_capacity")}: <strong>{result['Pd']:.2f} kN</strong></p>
        <p>{t("deficit")}: <strong>{deficit:.2f} kN ({deficit/applied_load*100:.1f}%)</strong></p>
        </div>
        """, unsafe_allow_html=True)

# ============== TAB 3: SECTION ==============
with tab3:
    st.markdown(f'<div class="subheader">{t("section_title")}</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        fig_section = plot_column_section(b, h, As, cover, d_bar)
        st.pyplot(fig_section)
    with col2:
        st.markdown(f"### {t('parameters')}")
        st.write(f"**Width**: {b} см")
        st.write(f"**Height**: {h} см")
        st.write(f"**Area**: {b*h} см²")
        st.write(f"**Reinforcement**: {As} см²")
        st.write(f"**Diameter**: {d_bar} мм")
        st.write(f"**Spacing**: {s_links} см")

# ============== TAB 4: GRAPHS ==============
with tab4:
    st.markdown(f'<div class="subheader">{t("temp_effect")}</div>', unsafe_allow_html=True)
    fig_temp = plot_temperature_effect()
    st.pyplot(fig_temp)
    
    st.markdown(f'<div class="subheader">{t("capacity_vs_temp")}</div>', unsafe_allow_html=True)
    fig_capacity = plot_capacity_vs_temperature(b, h, fc, fy, As, load_case)
    st.pyplot(fig_capacity)
    
    st.markdown(f'<div class="subheader">{t("data_table")}</div>', unsafe_allow_html=True)
    
    temps = [20, 100, 200, 300, 400, 500, 600]
    data = []
    for temp in temps:
        res = calculate_column_capacity(b, h, fc, fy, As, temp, load_case)
        data.append({
            'T (°C)': temp,
            'kc': f"{res['kc']:.3f}",
            'ks': f"{res['ks']:.3f}",
            'fc_eff': f"{res['fc_eff']:.1f}",
            'fy_eff': f"{res['fy_eff']:.1f}",
            'Pc (kN)': f"{res['Pc']:.2f}",
            'Ps (kN)': f"{res['Ps']:.2f}",
            'Pd (kN)': f"{res['Pd']:.2f}"
        })
    
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)

# ============== TAB 5: INFO ==============
with tab5:
    st.markdown(f'<div class="subheader">{t("book_info")}</div>', unsafe_allow_html=True)
    
    if st.session_state.language == "mn":
        st.write("""
        **Номын гарчиг**: Огнестойкость железобетонных конструкций
        **Зохиолчид**: В.М. Бубнов, А.С. Карпов
        **Хэвлүүлсэн**: 2008, Москва
        """)
    elif st.session_state.language == "ru":
        st.write("""
        **Название**: Огнестойкость железобетонных конструкций
        **Авторы**: В.М. Бубнов, А.С. Карпов
        **Издано**: 2008, Москва
        """)
    else:
        st.write("""
        **Title**: Fire Resistance of Reinforced Concrete Structures
        **Authors**: V.M. Bubnov, A.S. Karpov
        **Published**: 2008, Moscow
        """)
    
    st.markdown(f'<div class="subheader">{t("tech_info")}</div>', unsafe_allow_html=True)
    
    tech_text = {
        "mn": "**Хэрэглэсэн технологи**:\n- 🐍 Python\n- 🎨 Streamlit (веб фреймворк)\n- 📊 Matplotlib (график)\n- 🔢 NumPy (математик)\n- 📋 Pandas (өгөгдөл)",
        "ru": "**Используемые технологии**:\n- 🐍 Python\n- 🎨 Streamlit (веб-фреймворк)\n- 📊 Matplotlib (графики)\n- 🔢 NumPy (математика)\n- 📋 Pandas (данные)",
        "en": "**Technologies Used**:\n- 🐍 Python\n- 🎨 Streamlit (web framework)\n- 📊 Matplotlib (graphics)\n- 🔢 NumPy (mathematics)\n- 📋 Pandas (data)"
    }
    
    st.markdown(tech_text[st.session_state.language])
    
    st.markdown(f'<div class="subheader">{t("formulas")}</div>', unsafe_allow_html=True)
    
    formula_text = {
        "mn": "**Даацын хүч**:\n\nPn = Pc + Ps = (Ac × fc × kc) + (As × fy × ks)\n\nPd = Pn × φ",
        "ru": "**Несущая способность**:\n\nPn = Pc + Ps = (Ac × fc × kc) + (As × fy × ks)\n\nPd = Pn × φ",
        "en": "**Design Capacity**:\n\nPn = Pc + Ps = (Ac × fc × kc) + (As × fy × ks)\n\nPd = Pn × φ"
    }
    
    st.markdown(formula_text[st.session_state.language])

# Footer
st.markdown("---")
footer_text = {
    "mn": f"© 2024 Төмөр Бетон Галын Эсэргүүцлийн Тооцоолуур | Streamlit + Python | {datetime.now().strftime('%Y-%m-%d')}",
    "ru": f"© 2024 Калькулятор огнестойкости железобетона | Streamlit + Python | {datetime.now().strftime('%Y-%m-%d')}",
    "en": f"© 2024 Reinforced Concrete Fire Resistance Calculator | Streamlit + Python | {datetime.now().strftime('%Y-%m-%d')}"
}

st.markdown(f'<div style="text-align: center; color: #666; font-size: 0.9em;"><p>{footer_text[st.session_state.language]}</p></div>', 
            unsafe_allow_html=True)
