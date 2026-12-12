import streamlit as st
import os

from tarot import cards


# =========================
# 頁面基本設定
# =========================

st.set_page_config(
    page_title="塔羅牌圖鑑 | Arcana Tarot Lite",
    page_icon="📖",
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

st.title("📖 塔羅牌圖鑑")

st.write(
    "探索完整的 78 張塔羅牌，認識每張牌的象徵與正逆位意義。"
)

st.divider()


# =========================
# 統計牌組資料
# =========================

total_cards = len(cards)

major_cards = [
    card for card in cards
    if card["arcana"] == "Major"
]

minor_cards = [
    card for card in cards
    if card["arcana"] == "Minor"
]


# =========================
# 圖鑑總覽
# =========================

st.subheader("✦ 牌組總覽")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="塔羅牌總數",
        value=total_cards
    )

with col2:
    st.metric(
        label="大阿爾克那",
        value=len(major_cards)
    )

with col3:
    st.metric(
        label="小阿爾克那",
        value=len(minor_cards)
    )


st.divider()


# =========================
# 圖鑑介紹
# =========================

st.subheader("✦ 認識塔羅牌")

st.write(
    "塔羅牌共有 78 張，分為大阿爾克那與小阿爾克那。"
)

st.write(
    "大阿爾克那共有 22 張，呈現人生歷程與重要象徵；"
    "小阿爾克那共有 56 張，分為權杖、聖杯、寶劍與錢幣四種花色。"
)



# =========================
# 牌組分類篩選
# =========================

st.divider()
st.subheader("✦ 選擇牌組分類")

category = st.selectbox(
    "請選擇想瀏覽的塔羅牌",
    options=[
        "全部塔羅牌",
        "大阿爾克那",
        "小阿爾克那",
        "權杖",
        "聖杯",
        "寶劍",
        "錢幣"
    ]
)

# 建立分類對照表
category_mapping = {
    "權杖": "Wands",
    "聖杯": "Cups",
    "寶劍": "Swords",
    "錢幣": "Pentacles"
}


# =========================
# 塔羅牌搜尋
# =========================

st.divider()
st.subheader("✦ 搜尋塔羅牌")

search_query = st.text_input(
    "請輸入塔羅牌中文或英文名稱",
    placeholder="例如：愚者、The Fool"
)


# 根據選擇篩選牌卡
if category == "全部塔羅牌":

    filtered_cards = cards

elif category == "大阿爾克那":

    filtered_cards = [
        card for card in cards
        if card["arcana"] == "Major"
    ]

elif category == "小阿爾克那":

    filtered_cards = [
        card for card in cards
        if card["arcana"] == "Minor"
    ]

else:

    selected_suit = category_mapping[category]

    filtered_cards = [
        card for card in cards
        if card["suit"] == selected_suit
    ]


# =========================
# 依照搜尋文字篩選牌卡
# =========================

if search_query:

    filtered_cards = [
        card for card in filtered_cards
        if search_query.lower() in card["name"].lower()
        or search_query.lower() in card["name_zh"].lower()
    ]


# 顯示目前分類的牌卡數量
st.write(
    f"目前顯示：{len(filtered_cards)} 張塔羅牌"
)


# =========================
# 78 張塔羅牌展示
# =========================

st.divider()
st.subheader("✦ 完整塔羅牌收藏")


# 每列顯示四張牌
columns_per_row = 4

# 檢查是否有符合條件的牌卡
if not filtered_cards:

    st.warning(
        "找不到符合條件的塔羅牌，請嘗試其他搜尋文字或分類。"
    )

else:

    st.success(
        f"找到 {len(filtered_cards)} 張符合條件的塔羅牌。"
    )

    # 逐一展示符合條件的牌卡
    for start in range(
        0,
        len(filtered_cards),
        columns_per_row
    ):

        # 建立四欄
        cols = st.columns(columns_per_row)

        # 取得目前這一列的牌卡
        row_cards = filtered_cards[
            start:start + columns_per_row
        ]

        for index, card in enumerate(row_cards):

            with cols[index]:

                # 取得圖片路徑
                image_path = card.get("image")

                # 顯示塔羅牌圖片
                if image_path and os.path.exists(image_path):

                    st.image(
                        image_path,
                        use_container_width=True
                    )

                else:

                    st.warning("找不到圖片")

                # 顯示中英文名稱
                st.markdown(
                    f"**{card['name_zh']}**"
                )

                st.caption(card["name"])

                # 顯示正位與逆位牌義
                with st.expander("查看牌義"):

                    st.markdown("**✦ 正位牌義**")

                    st.write(card["upright"])

                    st.divider()

                    st.markdown("**✦ 逆位牌義**")

                    st.write(card["reversed"])

