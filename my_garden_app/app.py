import streamlit as st
import pandas as pd
from pathlib import Path

# ===== データ読み込み =====
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data.csv"
IMAGE_DIR = BASE_DIR / "images"

df = pd.read_csv(CSV_PATH)

st.title("🌼 My Garden Photo Finder")

# ===== タグ検索 =====
# ===== タグ検索（タグをボタンで選ぶバージョン）=====
st.write("タグを選択してください")

# CSV からタグ一覧を取り出して unique にする
all_tags = set()
for tags in df["tag"].dropna():
    for t in tags.split(","):
        all_tags.add(t.strip())

all_tags = sorted(all_tags)

# 選択されたタグを保存する
selected_button = st.session_state.get("selected_tag", None)

# ボタンを横並びで表示
cols = st.columns(4)
for i, tag in enumerate(all_tags):
    if cols[i % 4].button(tag):
        st.session_state["selected_tag"] = tag
        selected_button = tag

# ===== 絞り込み =====
if selected_button:
    st.success(f"選択中のタグ： {selected_button}")
    results = df[df["tag"].str.contains(selected_button, case=False, na=False)]
else:
    results = df

st.write(f"表示中：{len(results)} 件")

# ===== 検索結果の画像を表示 =====
cols = st.columns(4)

for i, row in results.iterrows():
    img_path = IMAGE_DIR / row["filename"]

    with cols[i % 4]:
        if img_path.exists():
            st.image(str(img_path), caption=row["tag"])
        else:
            st.write("画像が見つかりません：", row["filename"])
