import streamlit as st

# =========================
# 網站基本設定
# =========================

st.set_page_config(
    page_title="Arcana Tarot Lite",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# 網站整體 CSS
# =========================


st.markdown("""
<style>

/* 網站背景 */
.stApp {
    background-color: #111827;
    color: #E8DFC8;
}

/* 標題顏色 */
h1, h2, h3 {
    color: #C5A45B !important;
}

/* 左側導覽選單背景 */
section[data-testid="stSidebar"] {
    background-color: #172033;
    border-right: 1px solid #C5A45B;
}

/* 左側選單文字 */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span {
    color: #E8DFC8;
}

/* 左側選單連結 */
section[data-testid="stSidebar"] a {
    color: #E8DFC8 !important;
    text-decoration: none;
}

/* 選單滑鼠懸停效果 */
section[data-testid="stSidebar"] a:hover {
    background-color: #28364D;
    color: #C5A45B !important;
}

/* 左側選單內部分隔線 */
section[data-testid="stSidebar"] hr {
    border-color: #C5A45B;
}

/* 首頁區塊標題 */
h2, h3 {
    letter-spacing: 1px;
}

/* 首頁一般文字 */
.stApp p {
    line-height: 1.8;
}

/* 資訊提示框 */
div[data-testid="stAlert"] {
    background-color: #1B263B;
    border: 1px solid #C5A45B;
    border-radius: 12px;
}

/* 分隔線 */
hr {
    border-color: rgba(197, 164, 91, 0.4);
}

</style>
""", unsafe_allow_html=True)

# =========================
# 首頁歡迎區塊
# =========================

st.markdown("""
<div style="background: linear-gradient(135deg, #1B263B, #111827);
            padding: 50px 30px;
            border: 1px solid #C5A45B;
            border-radius: 18px;
            text-align: center;">

<h1 style="color: #C5A45B !important; font-size: 42px;">
🌙 ARCANA TAROT LITE
</h1>

<p style="color: #E8DFC8 !important; font-size: 20px;">
Discover the Wisdom of Tarot
</p>

<p style="color: #E8DFC8 !important; font-size: 16px;">
探索塔羅牌的象徵意義，開啟一段自我認識的旅程。
</p>

</div>
""", unsafe_allow_html=True)


# =========================
# 首頁內容
# =========================


st.write("")

st.subheader("✦ Welcome to Your Journey")

st.write(
    "歡迎來到 Arcana Tarot Lite！"
    "你可以透過左側導覽選單，探索不同的塔羅功能。"
)

st.divider()

# =========================
# 功能介紹
# =========================

st.subheader("Explore Our Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🔮 抽牌與解讀")
    st.write("選擇牌陣，探索塔羅牌帶來的象徵與啟發。")

with col2:
    st.markdown("### 📚 歷史紀錄")
    st.write("回顧過去的抽牌結果與完整解讀。")

with col3:
    st.markdown("### 📊 抽牌統計")
    st.write("觀察個人抽牌紀錄與牌組分布。")

st.divider()

st.subheader("✦ About Arcana Tarot")

st.write(
    "塔羅牌不僅是一套象徵性的牌卡，"
    "也能作為探索內在想法與整理思緒的媒介。"
)

st.write(
    "Arcana Tarot Lite 結合塔羅牌抽取、牌義解讀、"
    "歷史紀錄與統計分析，讓使用者能夠回顧每一次抽牌經驗。"
)

st.divider()

st.subheader("🌙 What You Can Discover")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ✨ 78 Tarot Cards")
    st.write("探索完整的 78 張塔羅牌，認識大阿爾克那與小阿爾克那的象徵意義。")

with col2:
    st.markdown("### 📜 Personal Reflection")
    st.write("透過抽牌紀錄與牌義整理，回顧不同時刻的想法與感受。")

# ===== 新增：首頁操作指引 =====

st.divider()

st.subheader("🪄 How to Get Started")

st.markdown("""
1. **進入抽牌與解讀**：選擇一張或三張牌的牌陣。
2. **查看牌義分析**：閱讀抽出的牌、正逆位與整體解讀。
3. **回顧歷史紀錄**：查看過去的抽牌結果。
4. **探索抽牌統計**：觀察自己的抽牌分布與牌組特徵。
""")

st.info("準備好開始了嗎？請從左側選單進入「抽牌與解讀」，展開你的塔羅探索之旅！")


# ===== 首頁頁尾 =====

st.caption(
    "ARCANA TAROT LITE | Discover the Wisdom of Tarot"
)
