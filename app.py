import streamlit as st

# Беттің баптаулары
st.set_page_config(page_title="Эко-Табыс Калькуляторы", page_icon="♻️", layout="centered")

# Дизайн (мәтін анық көрінуі үшін және жаңа блоктарға стиль)
st.markdown("""
    <style>
    .eco-card {
        background-color: #e8f5e9;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #4CAF50;
        margin-bottom: 10px;
        color: #212121;
    }
    .benefit-card {
        background-color: #e3f2fd;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #2196F3;
        margin-bottom: 10px;
        color: #212121;
    }
    .math-box {
        background-color: #fff3e0;
        padding: 15px;
        border-radius: 10px;
        border: 2px dashed #ff9800;
        color: #212121;
        font-size: 18px;
        margin-bottom: 20px;
    }
    /* ТАБЫС НӘТИЖЕСІ БЛОГЫ (Алтын түстес) */
    .result-box {
        background-color: #FFC107;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: #212121;
        font-size: 26px;
        font-weight: bold;
        margin-top: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("♻️ Эко-Табыс (Бастауыш сыныптар үшін)")
st.write("Қайта өңделетін заттарды жинап, табиғатты қорғағанымыз үшін қанша ақша ТАБАТЫНЫМЫЗДЫ бірге есептейік!")

# --- 1-БӨЛІМ: ҚОҚЫС ЖИНАУДЫҢ ПАЙДАСЫ ---
st.divider()
st.header("🌱 Бұл не үшін маңызды?")

st.markdown("""
<div class="benefit-card">
    <b>🦊 Жануарларды құтқарамыз:</b> Пластик табиғатта өте ұзақ жатады. Оны жинап алу арқылы біз құстар мен ормандағы аңдарды қорғаймыз.
</div>
<div class="benefit-card">
    <b>🌳 Ағаштарды сақтаймыз:</b> Ескі қағаздарды (макулатура) өткізсек, жаңа ағаштарды кесудің қажеті болмайды.
</div>
<div class="benefit-card">
    <b>💰 Қалтамызға ақша түседі:</b> Жиналған қағаз бен пластикті өткізіп, сыныппен бірге балмұздақ жеуге болады!
</div>
""", unsafe_allow_html=True)

# --- 2-БӨЛІМ: НАҚТЫ МЕКЕНЖАЙЛАР (КӨКШЕТАУ) ---
st.divider()
st.header("🌍 Қайда апарып өткіземіз?")
st.write("**Көкшетау** қаласында ақша төлейтін қабылдау нүктелері:")

st.markdown("""
<div class="eco-card">
    <b>📍 "LS Kokshetau" (Вторсырье қабылдау пункті)</b><br>
    <i>Не қабылдайды:</i> Макулатура (қағаз, картон), пластик, шыны.<br>
    <i>Мекенжай:</i> Уәлиханов көшесі, 183Б
</div>
<div class="eco-card">
    <b>📍 "Ls Ecolife" орталығы</b><br>
    <i>Не қабылдайды:</i> Пластик бөтелкелер, картон, алюминий қалбырлар.<br>
    <i>Мекенжай:</i> Абай көшесі, 51Д
</div>
<div class="eco-card">
    <b>📍 Вторсырье қабылдау пункті</b><br>
    <i>Не қабылдайды:</i> Қағаз, пластик, металл.<br>
    <i>Мекенжай:</i> Осипенко көшесі, 12
</div>
""", unsafe_allow_html=True)

# --- 3-БӨЛІМ: КАЛЬКУЛЯТОР ---
st.divider()
st.header("🧮 Математика: Қанша ақша табамыз?")

# Балаларға арналған табыс бағалары (1 қап үшін шамамен алынған)
prices = {
    "Макулатура (қағаз, картон, ескі дәптерлер)": 400,
    "Пластик бөтелкелер": 300,
    "Алюминий қалбырлар (сусын банкалары)": 800
}

# Интерфейс
waste_type = st.selectbox("Қандай заттарды жинадыңдар?", list(prices.keys()))
bags = st.number_input("Қанша қап (мөшек) болды?", min_value=1, max_value=20, value=3, step=1)

# Есептеу логикасы
price_per_bag = prices[waste_type]
total_income = price_per_bag * bags

# Балаларға арналған есептеу жолын көрсету
st.markdown(f"""
<div class="math-box">
    <b>Есептеу жолы:</b><br>
    {bags} қап × {price_per_bag} теңге = {total_income} теңге табыс
</div>
""", unsafe_allow_html=True)

# ЖАҢА: ҮЛКЕН ТАБЫС БЛОГЫ (Алтын түсті)
st.markdown(f"""
<div class="result-box">
    🎉 Біздің табатын ақшамыз: {total_income} ₸ 🎉
</div>
""", unsafe_allow_html=True)

st.caption("© 2026 Эко-Қазақстан жобасы")
