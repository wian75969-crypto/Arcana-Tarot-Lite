
import streamlit as st

from history_manager import load_history


# =========================
# 頁面基本設定
# =========================

st.set_page_config(
    page_title="抽牌統計 | Arcana Tarot Lite",
    page_icon="📊",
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

/* 統計卡片輔助文字 */
[data-testid="stMetricDelta"] {
    color: #E8DFC8 !important;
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

st.title("📊 抽牌統計分析")

st.write(
    "透過歷史抽牌紀錄，觀察牌組分布與正逆位出現情況。"
)

st.divider()


# =========================
# 讀取歷史紀錄
# =========================

history = load_history()


# =========================
# 抽牌總覽統計
# =========================

st.subheader("✦ 抽牌總覽")

# 計算抽牌紀錄總數
total_readings = len(history)

# 計算累計抽牌張數
total_cards = sum(
    len(record.get("cards", []))
    for record in history
)

# 建立三欄式統計卡片
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="抽牌紀錄總數",
        value=total_readings
    )

with col2:
    st.metric(
        label="累計抽牌張數",
        value=total_cards
    )

with col3:
    if total_readings > 0:
        average = total_cards / total_readings
    else:
        average = 0

    st.metric(
        label="平均每次抽牌張數",
        value=f"{average:.1f}"
    )


# =========================
# 正逆位統計
# =========================

st.divider()
st.subheader("✦ 正位與逆位統計")

# 初始化正逆位數量
upright_count = 0
reversed_count = 0

# 逐筆讀取歷史紀錄
for record in history:

    # 讀取該次抽牌的所有牌
    card_records = record.get("cards", [])

    for card in card_records:

        if card.get("position") == "正位":
            upright_count += 1

        elif card.get("position") == "逆位":
            reversed_count += 1


# 計算總牌數
position_total = upright_count + reversed_count

# 建立兩欄統計卡片
col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="正位出現次數",
        value=upright_count
    )

with col2:
    st.metric(
        label="逆位出現次數",
        value=reversed_count
    )


# 顯示正逆位比例
if position_total > 0:

    upright_percentage = (
        upright_count / position_total * 100
    )

    reversed_percentage = (
        reversed_count / position_total * 100
    )

    st.write(
        f"正位比例：{upright_percentage:.1f}%"
    )

    st.write(
        f"逆位比例：{reversed_percentage:.1f}%"
    )

else:
    st.info("目前還沒有足夠的抽牌紀錄可以統計。")


# =========================
# 大小阿爾克那統計
# =========================

st.divider()
st.subheader("✦ 大小阿爾克那統計")

# 初始化大小阿爾克那數量
major_count = 0
minor_count = 0

# 逐筆讀取歷史紀錄
for record in history:

    card_records = record.get("cards", [])

    for card in card_records:

        if card.get("arcana") == "Major":
            major_count += 1

        elif card.get("arcana") == "Minor":
            minor_count += 1


# 計算總牌數
arcana_total = major_count + minor_count

# 建立兩欄統計卡片
col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="大阿爾克那",
        value=major_count
    )

with col2:
    st.metric(
        label="小阿爾克那",
        value=minor_count
    )


# 顯示大小阿爾克那比例
if arcana_total > 0:

    major_percentage = (
        major_count / arcana_total * 100
    )

    minor_percentage = (
        minor_count / arcana_total * 100
    )

    st.write(
        f"大阿爾克那比例：{major_percentage:.1f}%"
    )

    st.write(
        f"小阿爾克那比例：{minor_percentage:.1f}%"
    )

else:
    st.info("目前還沒有足夠的抽牌紀錄可以統計。")


# =========================
# 四種花色統計
# =========================

st.divider()
st.subheader("✦ 四種花色統計")

# 初始化四種花色數量
suit_counts = {
    "Wands": 0,
    "Cups": 0,
    "Swords": 0,
    "Pentacles": 0
}

# 逐筆讀取歷史紀錄
for record in history:

    card_records = record.get("cards", [])

    for card in card_records:

        suit = card.get("suit")

        if suit in suit_counts:
            suit_counts[suit] += 1


# 花色中文名稱
suit_names = {
    "Wands": "權杖",
    "Cups": "聖杯",
    "Swords": "寶劍",
    "Pentacles": "錢幣"
}

# 建立四欄統計卡片
cols = st.columns(4)

for index, (suit, count) in enumerate(suit_counts.items()):

    with cols[index]:

        st.metric(
            label=suit_names[suit],
            value=count
        )


# 計算小阿爾克那花色總數
suit_total = sum(suit_counts.values())

if suit_total > 0:

    st.write("**各花色出現比例**")

    for suit, count in suit_counts.items():

        percentage = count / suit_total * 100

        st.write(
            f"{suit_names[suit]}：{percentage:.1f}%"
        )

else:
    st.info("目前還沒有小阿爾克那的抽牌紀錄。")


# =========================
# 四種花色長條圖
# =========================

st.divider()
st.subheader("✦ 四種花色分布圖")

# 找出最大出現次數
max_count = max(suit_counts.values())

# 逐一顯示四種花色
for suit, count in suit_counts.items():

    suit_name = suit_names[suit]

    # 計算長條比例
    if max_count > 0:
        bar_width = count / max_count * 100
    else:
        bar_width = 0

    # 顯示花色名稱
    st.write(f"**{suit_name}：{count} 張**")

    # 使用 Streamlit 原生進度條
    st.progress(
        bar_width / 100,
        text=f"{bar_width:.1f}%"
    )


# =========================
# 正逆位比例視覺化
# =========================

st.divider()
st.subheader("✦ 正位與逆位比例")

if position_total > 0:

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="正位比例",
            value=f"{upright_percentage:.1f}%"
        )

        st.progress(
            upright_percentage / 100,
            text="正位"
        )

    with col2:
        st.metric(
            label="逆位比例",
            value=f"{reversed_percentage:.1f}%"
        )

        st.progress(
            reversed_percentage / 100,
            text="逆位"
        )

else:
    st.info("目前還沒有足夠的抽牌紀錄可以統計。")


# =========================
# 大小阿爾克那比例視覺化
# =========================

st.divider()
st.subheader("✦ 大小阿爾克那比例")

if arcana_total > 0:

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="大阿爾克那比例",
            value=f"{major_percentage:.1f}%"
        )

        st.progress(
            major_percentage / 100,
            text="大阿爾克那"
        )

    with col2:
        st.metric(
            label="小阿爾克那比例",
            value=f"{minor_percentage:.1f}%"
        )

        st.progress(
            minor_percentage / 100,
            text="小阿爾克那"
        )

else:
    st.info("目前還沒有足夠的抽牌紀錄可以統計。")
