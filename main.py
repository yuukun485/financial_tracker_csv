#【ライブラリのインポート】
import streamlit as st 
import pandas as pd 
#import matplotlib.pyplot as plt 
#import matplotlib.font_manager as fm 
import datetime
import os


# 【ブラウザタブの表示設定】
st.set_page_config(
    page_title="Financial_Tracker",
    page_icon=":monerybag",
    layout="centered",
    initial_sidebar_state="auto"
)

#【メインタイトルとタブ分割】
st.title("金融資産管理アプリ")
tab1, tab2, tab3, tab4=st.tabs(["金融資産一覧","新規登録フォーム","削除フォーム","編集フォーム"])

#【CSVファイルの読み込み-ファイルが存在しなければ新規作成】
CSV_FILE_PATH = "financial_tracker.csv"
def load_data():
    if os.path.exists(CSV_FILE_PATH):
        return pd.read_csv(CSV_FILE_PATH,index_col="id")
    else:
        return pd.Dataframe(columns=["date","title","account_name","category1",])

# CSVファイルのパス
# このファイルをカレントディレクトリに作成します
CSV_FILE_PATH = 'finance_data.csv'

# --- データ読み込み・保存の関数 ---
def load_data():
    """CSVファイルからデータを読み込む。ファイルが存在しない場合は空のDataFrameを返す。"""
    if os.path.exists(CSV_FILE_PATH):
        # id列をインデックスとして読み込む
        return pd.read_csv(CSV_FILE_PATH, index_col='id')
    else:
        # 新しいファイル用に列を定義
        return pd.DataFrame(columns=['title', 'amount', 'date'])

def save_data(df):
    """DataFrameをCSVファイルに保存する。"""
    # インデックス（id）も含めてCSVに書き込む
    df.to_csv(CSV_FILE_PATH, index=True)

# --- Streamlitアプリのメインロジック ---
st.title("CSVデータ管理アプリ")

# セッション状態の初期化
# このフラグを使って、データ変更後にUIを再描画します
if 'data_changed' not in st.session_state:
    st.session_state.data_changed = False

