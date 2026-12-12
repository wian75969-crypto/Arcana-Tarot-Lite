
import streamlit as st
from datetime import datetime
import os

from tarot import cards, tarot_reading
from ai_reading import generate_reading
from history_manager import add_history


# =========================
# 頁面基本設定
# =========================

st.set_page_config(
    page_title="抽牌與解讀 | Arcana Tarot Lite",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================
# 建立歷史紀錄資料
# =========================

def create_history_record(results, reading_number):
    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "reading_number": reading_number,
        "cards": [],
        "interpretation": generate_reading(results)
    }

    for result in results:
        card = result["card"]

        card_record = {
            "name": card["name"],
            "name_zh": card["name_zh"],
            "arcana": card["arcana"],
            "suit": card["suit"],
            "position": result["position"],
            "meaning": result["meaning"],
            "image": card.get("image")
        }

        record["cards"].append(card_record)

    return record


# =========================
# 初始化 Session State
# =========================

if "results" not in st.session_state:
    st.session_state.results = None

if "reading_number" not in st.session_state:
    st.session_state.reading_number = 1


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

.reading-title {
    color: #C5A45B;
    font-size: 24px;
    font-weight: bold;
    text-align: center;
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

st.title("🔮 抽牌與牌義解讀")

st.write(
    "選擇你的牌陣，讓塔羅牌帶領你探索不同面向的想法。"
)

st.divider()


# =========================
# 牌陣選擇
# =========================

st.subheader("✦ 選擇你的牌陣")

selected_number = st.selectbox(
    "請選擇抽牌張數",
    options=[1, 3],
    format_func=lambda x: "單張牌陣（今日指引）" if x == 1 else "三張牌陣（過去・現在・未來）",
    key="selected_number"
)

st.write("")

if selected_number == 1:
    st.info("單張牌陣：透過一張牌，探索當下值得留意的方向。")
else:
    st.info("三張牌陣：分別探索過去、現在與未來的象徵意義。")


# =========================
# 開始抽牌
# =========================

st.write("")

if st.button("🌙 開始抽牌", use_container_width=True):

    # 保存本次抽牌張數
    st.session_state.reading_number = selected_number

    # 執行抽牌
    st.session_state.results = tarot_reading(
        cards,
        selected_number
    )

    # 建立並儲存歷史紀錄
    record = create_history_record(
        st.session_state.results,
        selected_number
    )

    add_history(record)

    st.success("抽牌完成！")


# =========================
# 顯示抽牌結果
# =========================

if st.session_state.results:

    st.divider()
    st.subheader("✦ 你的塔羅牌")

    results = st.session_state.results

    if st.session_state.reading_number == 1:
        position_titles = ["今日指引"]
    else:
        position_titles = ["過去", "現在", "未來"]

    cols = st.columns(len(results))

    for index, result in enumerate(results):

        card = result["card"]

        with cols[index]:

            st.markdown(
                f'<p class="reading-title">{position_titles[index]}</p>',
                unsafe_allow_html=True
            )

            image_path = card.get("image")

            if image_path and os.path.exists(image_path):
                st.image(image_path, use_container_width=True)
            else:
                st.warning("找不到這張塔羅牌的圖片。")

            st.markdown(
                f"### {card['name_zh']}"
            )

            st.write(f"英文名稱：{card['name']}")
            st.write(f"正逆位：{result['position']}")

            # 顯示牌義
            st.markdown("**✦ 牌義解析**")

            st.write(result["meaning"])


    # =========================
    # 整體牌陣解讀
    # =========================

    st.divider()

    st.subheader("✦ 整體牌陣解讀")

    reading = generate_reading(results)

    st.markdown(reading)


    # =========================
    # 重新抽牌
    # =========================

    st.divider()

    if st.button("🔄 重新抽牌", use_container_width=True):

        # 使用原本的抽牌張數
        reading_number = st.session_state.reading_number

        # 再次執行抽牌
        new_results = tarot_reading(
            cards,
            reading_number
        )

        # 更新目前抽牌結果
        st.session_state.results = new_results

        # 建立新的歷史紀錄
        record = create_history_record(
            new_results,
            reading_number
        )

        add_history(record)

        # 重新整理頁面
        st.rerun()

