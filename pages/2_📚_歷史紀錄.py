
import streamlit as st
import os

from history_manager import load_history, clear_history


# =========================
# 頁面基本設定
# =========================

st.set_page_config(
    page_title="歷史紀錄 | Arcana Tarot Lite",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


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

.stButton > button:hover {
    background-color: #E0C47A;
    color: #111827;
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

st.title("📚 抽牌歷史紀錄")

st.write(
    "回顧過去的抽牌結果，重新探索每一次牌面帶來的象徵與啟發。"
)

st.divider()

# =========================
# 讀取歷史紀錄
# =========================

history = load_history()


# =========================
# 顯示紀錄總數
# =========================

st.subheader("✦ 紀錄總覽")

if not history:
    st.info("目前還沒有任何抽牌紀錄。")

else:
    st.success(f"目前共有 {len(history)} 筆抽牌紀錄")


# =========================
# 顯示歷史紀錄詳細內容
# =========================

if history:

    st.divider()
    st.subheader("✦ 歷史紀錄列表")

    for index, record in enumerate(history, start=1):

        timestamp = record.get("timestamp", "時間不詳")
        reading_number = record.get("reading_number", 0)

        with st.expander(
            f"📅 {timestamp}｜{reading_number} 張牌"
        ):

            card_records = record.get("cards", [])

            cols = st.columns(max(1, len(card_records)))

            for i, card in enumerate(card_records):

                with cols[i]:

                    st.markdown(
                        f"### {card.get('name_zh', '未知牌名')}"
                    )

                    image_path = card.get("image")

                    if image_path and os.path.exists(image_path):
                        st.image(
                            image_path,
                            use_container_width=True
                        )
                    else:
                        st.warning("找不到這張塔羅牌的圖片。")

                    st.write(
                        f"英文名稱：{card.get('name', '未知')}"
                    )

                    st.write(
                        f"正逆位：{card.get('position', '未知')}"
                    )

                    st.write(
                        f"牌義：{card.get('meaning', '無資料')}"
                    )

            st.divider()

            st.markdown("### ✦ 當時的完整解讀")

            st.markdown(
                record.get(
                    "interpretation",
                    "目前沒有解讀內容。"
                )
            )


# =========================
# 歷史紀錄管理
# =========================

if history:

    st.divider()
    st.subheader("⚙️ 歷史紀錄管理")

    if "confirm_clear_history" not in st.session_state:
        st.session_state.confirm_clear_history = False

    if st.button("🗑️ 清除所有歷史紀錄"):

        st.session_state.confirm_clear_history = True

    if st.session_state.confirm_clear_history:

        st.warning("確定要清除所有歷史紀錄嗎？此操作無法復原。")

        col1, col2 = st.columns(2)

        with col1:

            if st.button("確認清除"):

                clear_history()

                st.session_state.confirm_clear_history = False

                st.success("歷史紀錄已清除！")

                st.rerun()

        with col2:

            if st.button("取消"):

                st.session_state.confirm_clear_history = False

                st.rerun()
