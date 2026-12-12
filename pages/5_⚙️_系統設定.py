import streamlit as st

from history_manager import load_history, clear_history


# =========================
# 頁面基本設定
# =========================

st.set_page_config(
    page_title="系統設定 | Arcana Tarot Lite",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# 初始化 Session State
# =========================

if "confirm_clear_settings" not in st.session_state:
    st.session_state.confirm_clear_settings = False


# =========================
# 網站整體樣式
# =========================

st.markdown("""
<style>

.stApp {
    background-color: #111827;
    color: #E8DFC8;
}

h1, h2, h3 {
    color: #C5A45B !important;
}

.stButton > button {
    background-color: #C5A45B;
    color: #111827;
    border-radius: 10px;
    border: none;
    padding: 8px 20px;
    font-weight: bold;
}

/* 統計卡片標題 */
[data-testid="stMetricLabel"] {
    color: #E8DFC8 !important;
    font-size: 16px !important;
}

/* 統計卡片數字 */
[data-testid="stMetricValue"] {
    color: #E0C47A !important;
    font-size: 32px !important;
    font-weight: bold !important;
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

</style>
""", unsafe_allow_html=True)


# =========================
# 頁面標題
# =========================

st.title("⚙️ 系統設定")

st.write(
    "查看 Arcana Tarot Lite 的網站資訊、功能介紹與資料管理。"
)

st.divider()


# =========================
# 網站基本資訊
# =========================

st.subheader("✦ 關於 Arcana Tarot Lite")

st.markdown(
    """
    ### 🌙 Arcana Tarot Lite

    一個以 Python 與 Streamlit 建立的塔羅牌探索網站。

    透過 78 張完整塔羅牌，使用者可以進行抽牌、
    查看牌義、保存歷史紀錄，以及分析過去的抽牌結果。

    本網站以塔羅牌的象徵意義作為自我反思與探索的參考。
    """
)

st.divider()


# =========================
# 網站版本資訊
# =========================

st.subheader("✦ 系統版本資訊")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        label="網站名稱",
        value="Arcana Tarot Lite"
    )

with col2:

    st.metric(
        label="版本",
        value="1.0.0"
    )


st.divider()


# =========================
# 網站功能介紹
# =========================

st.subheader("✦ 網站功能")

features = [
    {
        "name": "🔮 抽牌與解讀",
        "description": "提供單張與三張牌陣，並顯示正位、逆位牌義及整體解讀。"
    },
    {
        "name": "📚 歷史紀錄",
        "description": "保存每次抽牌結果，方便日後回顧。"
    },
    {
        "name": "📊 抽牌統計",
        "description": "分析抽牌次數、正逆位比例、大小阿爾克那及四種花色。"
    },
    {
        "name": "📖 塔羅牌圖鑑",
        "description": "瀏覽完整 78 張塔羅牌，並搜尋牌名及查看正逆位牌義。"
    }
]

for feature in features:

    with st.expander(feature["name"]):

        st.write(feature["description"])


st.divider()


# =========================
# 使用提醒
# =========================

st.subheader("✦ 使用提醒")

st.info(
    "塔羅牌解讀屬於象徵性與娛樂性質的參考，"
    "適合用於自我反思，不應取代個人的理性判斷。"
)


# =========================
# 歷史紀錄資料狀態
# =========================

st.divider()
st.subheader("✦ 歷史紀錄資料狀態")

# 讀取歷史紀錄
history = load_history()

# 計算紀錄總數
total_readings = len(history)

# 計算累計抽牌張數
total_cards = sum(
    len(record.get("cards", []))
    for record in history
)

# 建立兩欄統計卡片
col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="保存的抽牌紀錄",
        value=total_readings
    )

with col2:
    st.metric(
        label="累計抽牌張數",
        value=total_cards
    )

# 顯示資料狀態
if total_readings > 0:

    st.success(
        "目前歷史紀錄資料正常保存。"
    )

else:

    st.info(
        "目前尚無抽牌紀錄，可以前往抽牌與解讀頁面開始使用。"
    )


# =========================
# 歷史紀錄管理
# =========================

st.divider()
st.subheader("✦ 歷史紀錄管理")

if total_readings > 0:

    st.write(
        "如果想重新開始使用，可以清除目前保存的所有抽牌紀錄。"
    )

    if st.button(
        "🗑️ 清除所有歷史紀錄",
        use_container_width=True
    ):

        st.session_state.confirm_clear_settings = True

    # 第二次確認
    if st.session_state.confirm_clear_settings:

        st.warning(
            "確定要清除所有歷史紀錄嗎？此操作無法復原。"
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button("確認清除"):

                clear_history()

                st.session_state.confirm_clear_settings = False

                st.success("歷史紀錄已清除！")

                st.rerun()

        with col2:

            if st.button("取消"):

                st.session_state.confirm_clear_settings = False

                st.rerun()

else:

    st.info("目前沒有歷史紀錄，不需要清除。")
