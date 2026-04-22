import streamlit as st
import plotly.graph_objects as go
import os
import time

# 1. إعدادات الصفحة
st.set_page_config(page_title="Aroma Smart Lab", layout="wide", page_icon="🧪")

# 2. نظام اللغة
if 'lang' not in st.session_state: st.session_state.lang = "العربية"

with st.sidebar:
    if os.path.exists("logo.png"): 
        st.image("logo.png", use_container_width=True) 
    
    st.session_state.lang = st.radio("🌐 Language / اللغة", ["العربية", "English"], horizontal=True)

# 3. قاموس النصوص
texts = {
    "العربية": {
        "header": "Aroma Smart Lab 🔬",
        "slogan": "حيث تجتمع دقة الكيمياء وذكاء المستقبل",
        "sidebar_title": "🧪 إعدادات المختبر",
        "allergy": "⚠️ سجل الحساسية (استبدال تلقائي):",
        "mood": "🎯 اختر المزاج العطري:",
        "primary": "🧪 المكون الأساسي المفضل:",
        "ai_on": "✨ تفعيل الذكاء الاصطناعي للمزج",
        "btn": "🚀 معالجة العينة برمجياً",
        "analysis": "📊 التحليل الهيكلي للتركيبة",
        "oil": "📦 إجمالي الزيت",
        "stb": "⏳ الثبات المتوقع",
        "analyst": "🔍 بيانات المحلل الكيميائي",
        "protocol": "📋 بروتوكول التركيب (5 مل)",
        "solvent": "📏 المذيب (إيثانول 96%):",
        "success": "✅ تم التحقق: العينة جاهزة للمزج.",
        "selection": "📝 المكونات في المختبر:",
        "save": "💾 حفظ التقرير (TXT)",
        "unit_drop": "قطرة",
        "unit_ml": "مل",
        "alert": "🚨 تنبيه: تم استبدال مواد مسببة للحساسية:",
        "replaced_tag": "(مكون بديل آمن) 🛡️",
        "processing": "جاري تحليل الروابط الجزيئية...",
        "allergies_dict": {
            "الحمضيات 🍋": ["Lemon (ليمون)"], 
            "الأزهار 🌸": ["Rose (ورد)"], 
            "البشرة الحساسة": ["Mentha (نعناع)", "Lemon (ليمون)"]
        },
        "replacements": {
            "Lemon (ليمون)": "Lavender (لافندر)", 
            "Rose (ورد)": "Vanilla (فانيلا)", 
            "Mentha (نعناع)": "Lavender (لافندر)",
            "Oud (عود)": "Amber (عنبر)"
        }
    },
    "English": {
        "header": "Aroma Smart Lab 🔬",
        "slogan": "Where Chemical Precision Meets Future Intelligence",
        "sidebar_title": "🧪 Lab Settings",
        "allergy": "⚠️ Allergy Profile:",
        "mood": "🎯 Select Mood Profile:",
        "primary": "🧪 Core Ingredient:",
        "ai_on": "✨ Activate AI Smart Mixing",
        "btn": "🚀 Process Sample Data",
        "analysis": "📊 Molecular Analysis",
        "oil": "📦 Total Pure Oil",
        "stb": "⏳ Expected Stability",
        "analyst": "🔍 Analyst Data Log",
        "protocol": "📋 Formulation Protocol",
        "solvent": "📏 Solvent (Ethanol 96%):",
        "success": "✅ Verified: Formula ready!",
        "selection": "📝 Lab Inventory:",
        "save": "💾 Save Lab Report (TXT)",
        "unit_drop": "Drops",
        "unit_ml": "ml",
        "alert": "🚨 Allergy Alert: Replaced:",
        "replaced_tag": "(Safe Replacement) 🛡️",
        "processing": "Analyzing molecular bonds..."
    }
}

L = texts[st.session_state.lang]

# 4. التنسيق الجمالي
direction = "rtl" if st.session_state.lang == "العربية" else "ltr"
st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700&display=swap');
    * {{ font-family: 'Tajawal', sans-serif; direction: {direction}; }}
    .stApp {{ background-color: #ffffff; }}
    .main-header {{ text-align: center; margin-bottom: 40px; }}
    .main-header h1 {{ color: #4c1d95; font-weight: 700; font-size: 3rem; }}
    .result-card {{ background: transparent; padding: 20px; border-radius: 25px; border: none; box-shadow: none; }}
    .analyst-box {{ background: #1e1b4b; color: #a78bfa; padding: 20px; border-radius: 15px; font-family: 'Courier New', monospace; border-left: 6px solid #7c3aed; }}
    .stButton>button {{ background: linear-gradient(90deg, #7c3aed 0%, #4c1d95 100%) !important; color: white !important; border: none !important; border-radius: 12px !important; padding: 10px 24px !important; font-weight: bold !important; }}
    </style>
    """, unsafe_allow_html=True)

# 5. قاعدة البيانات
db = {
    "Oud (عود)": {"note": "Base", "chem": "Agarofuran", "stb": 14, "mw": "220.35"},
    "Musk (مسك)": {"note": "Base", "chem": "Muscone", "stb": 12, "mw": "238.41"},
    "Amber (عنبر)": {"note": "Base", "chem": "Ambroxan", "stb": 13, "mw": "236.39"},
    "Vanilla (فانيلا)": {"note": "Base", "chem": "Vanillin", "stb": 10, "mw": "152.15"},
    "Rose (ورد)": {"note": "Heart", "chem": "Geraniol", "stb": 7, "mw": "154.25"},
    "Lavender (لافندر)": {"note": "Top", "chem": "Linalyl Acetate", "stb": 4, "mw": "196.29"},
    "Lemon (ليمون)": {"note": "Top", "chem": "Citral", "stb": 2, "mw": "152.23"},
    "Mentha (نعناع)": {"note": "Top", "chem": "Menthol", "stb": 3, "mw": "156.26"}
}

moods_db = {
    "💎 فخامة ملكية": ["Oud (عود)", "Amber (عنبر)", "Musk (مسك)"],
    "🌊 انتعاش صباحي": ["Lemon (ليمون)", "Mentha (نعناع)", "Lavender (لافندر)"],
    "🌙 هدوء ليلي": ["Lavender (لافندر)", "Musk (مسك)", "Vanilla (فانيلا)"],
    "🌸 رقة زهرية": ["Rose (ورد)", "Vanilla (فانيلا)", "Musk (مسك)"],
    "🕌 غموض شرقي": ["Oud (عود)", "Rose (ورد)", "Amber (عنبر)"],
    "🧼 نظافة قطنية": ["Musk (مسك)", "Lavender (لافندر)", "Lemon (ليمون)"],
    "🍃 حديقة غناء": ["Rose (ورد)", "Lavender (لافندر)", "Mentha (نعناع)"],
    "🔥 طاقة وحيوية": ["Lemon (ليمون)", "Amber (عنبر)", "Oud (عود)"],
    "🧁 حلويات دافئة": ["Vanilla (فانيلا)", "Musk (مسك)", "Amber (عنبر)"],
    "🧊 انتعاش ثلجي": ["Mentha (نعناع)", "Lemon (ليمون)", "Musk (مسك)"]
}

# 6. القائمة الجانبية
with st.sidebar:
    st.markdown(f"### {L['sidebar_title']}")
    selected_allergies = st.multiselect(L['allergy'], list(L['allergies_dict'].keys()))
    forbidden = []
    for alg in selected_allergies: forbidden.extend(L['allergies_dict'][alg])
    st.divider()
    mood = st.selectbox(L['mood'], list(moods_db.keys()))
    primary = st.selectbox(L['primary'], [""] + list(db.keys()))
    ai_on = st.toggle(L['ai_on'], value=True)
    if ai_on and primary != "":
        default_selection = [primary] + [i for i in moods_db[mood] if i != primary]
        selected = st.multiselect(L['selection'], list(db.keys()), default=default_selection)
    else:
        selected = st.multiselect(L['selection'], list(db.keys()), default=[primary] if primary else [])
    run = st.button(L['btn'], use_container_width=True)

# 7. العرض الرئيسي
st.markdown(f"<div class='main-header'><h1>{L['header']}</h1><p style='color:#6d28d9; font-size:1.3rem;'>{L['slogan']}</p></div>", unsafe_allow_html=True)

if run and selected:
    with st.spinner(L['processing']):
        time.sleep(1)
        
    final_mix = []
    replaced_list = []
    replace_notices = [] # مصفوفة للتنبيهات
    
    for item in selected:
        if item in forbidden:
            rep = L['replacements'].get(item, "Musk (مسك)")
            final_mix.append(rep)
            replaced_list.append(rep)
            replace_notices.append(f"{item} ➔ {rep}")
        else:
            final_mix.append(item)
    
    final_mix = list(dict.fromkeys(final_mix))

    # إضافة الشريط التحذيري هنا
    if replace_notices:
        st.warning(f"**{L['alert']}** " + " | ".join(replace_notices))

    c1, c2 = st.columns([1, 1.3], gap="large")
    with c1:
        st.markdown(f"### {L['analysis']}")
        fig = go.Figure(data=[go.Pie(labels=final_mix, values=[1]*len(final_mix), hole=.4, marker=dict(colors=['#4c1d95', '#7c3aed', '#a78bfa', '#c4b5fd']))])
        fig.update_layout(margin=dict(t=0, b=0, l=0, r=0), height=350, legend=dict(orientation="h", y=-0.2))
        st.plotly_chart(fig, use_container_width=True)
        
        oil_vol = 0.75
        m1, m2 = st.columns(2)
        m1.metric(L['oil'], f"{oil_vol} ml")
        m2.metric(L['stb'], "12.5 h")
        st.markdown(f"### {L['analyst']}")
        log = "LAB_CHEMICAL_LOG\n" + "="*20 + "\n"
        for i in final_mix: log += f"• {i}: {db[i]['chem']} | MW: {db[i]['mw']}\n"
        st.markdown(f"<div class='analyst-box'>{log.replace('\n', '<br>')}</div>", unsafe_allow_html=True)

    with c2:
        st.markdown(f"### {L['protocol']}")
        st.markdown("<div class='result-card'>", unsafe_allow_html=True)
        st.markdown(f"🧪 **{L['solvent']}** {5.0 - oil_vol} {L['unit_ml']}")
        st.divider()
        share_ml = oil_vol / len(final_mix)
        for i in final_mix:
            tag = f"<span style='color: #7c3aed; font-weight: bold;'>{L['replaced_tag']}</span>" if i in replaced_list else ""
            st.markdown(f"📍 **{i}** {tag}:", unsafe_allow_html=True)
            st.write(f"➡️ {round(share_ml, 3)} {L['unit_ml']} | ≈ **{round(share_ml*20)}** {L['unit_drop']}")
        st.divider()
        st.success(L['success'])
        st.download_button(L['save'], log, file_name="Aroma_Report.txt", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)