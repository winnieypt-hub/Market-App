import streamlit as st
import pandas as pd
from datetime import datetime
import os

# 設定網頁標題
st.set_page_config(page_title="買菜記帳", page_icon="🥬")

FILE_NAME = 'market_data.csv'

# 讀取資料
def load_data():
    if os.path.exists(FILE_NAME):
        return pd.read_csv(FILE_NAME)
    else:
        return pd.DataFrame(columns=["日期", "品項", "分類", "金額"])

# 儲存資料
def save_data(df):
    df.to_csv(FILE_NAME, index=False)

df = load_data()

st.title("🛒 市場買菜記帳")

# 輸入區塊
with st.form("entry_form", clear_on_submit=True):
    col1, col2 = st.columns([2, 1]) 
    with col1:
        item = st.text_input("品項", placeholder="例如：透抽")
    with col2:
        amount = st.number_input("金額", step=10)

    # 分類選擇
    category = st.radio("分類", ["🥬 蔬菜", "🥩 肉類", "🐟 海鮮", "🍎 水果", "🧂 雜貨"], horizontal=True)
    
    # 送出按鈕
    submitted = st.form_submit_button("✅ 記一筆")

    if submitted and amount > 0:
        new_entry = {
            "日期": datetime.now().strftime("%Y-%m-%d"),
            "品項": item if item else category,
            "分類": category,
            "金額": amount
        }
        # 使用 pd.concat 來新增資料
        df = pd.concat([pd.DataFrame([new_entry]), df], ignore_index=True)
        save_data(df)
        st.success(f"已記錄：${amount}")
        st.rerun()

# 顯示今日花費
st.divider()
today = datetime.now().strftime("%Y-%m-%d")
# 篩選今日資料
today_df = df[df['日期'] == today]
total = today_df['金額'].sum()

st.metric("今日累積花費", f"${total}")

# 顯示最近 5 筆紀錄
st.caption("最近 5 筆紀錄：")
st.dataframe(df.head(5), hide_index=True)