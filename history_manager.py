
import streamlit as st


# =========================
# 設定歷史紀錄的 Session State
# =========================

HISTORY_KEY = "reading_history"


# =========================
# 讀取歷史紀錄
# =========================

def load_history():

    if HISTORY_KEY not in st.session_state:
        st.session_state[HISTORY_KEY] = []

    return st.session_state[HISTORY_KEY]


# =========================
# 儲存歷史紀錄
# =========================

def save_history(history):

    st.session_state[HISTORY_KEY] = history


# =========================
# 新增一筆歷史紀錄
# =========================

def add_history(record):

    history = load_history()

    # 將最新紀錄放在最前面
    history.insert(0, record)

    save_history(history)


# =========================
# 清除所有歷史紀錄
# =========================

def clear_history():

    save_history([])
