import pandas as pd 
from pathlib import Path
from transformers import pipeline

# ====== 設定 ======
BASE_DIR = Path(".")  # ← カレントフォルダ（my_garden_app）を使う
IMAGE_DIR = BASE_DIR / "images"
CSV_PATH = BASE_DIR / "data.csv"

# ====== 手動タグのCSV読み込み ======
df = pd.read_csv(CSV_PATH)

# すでにタグがついているファイル
manual_files = set(df['filename'])

# 全画像ファイル一覧
image_files = list(IMAGE_DIR.glob("*.jpg"))

# ====== AIモデル準備 ======
classifier = pipeline("image-classification", model="google/vit-base-patch16-224")

# ====== 自動タグ付け ======
auto_rows = []
for img_path in image_files:
    fname = img_path.name

    # 手動タグがあるものはスキップ
    if fname in manual_files:
        continue

    print(f"推論中：{fname}")

    preds = classifier(str(img_path))
    # もっともスコアが高いタグを取る
    best = preds[0]['label']

    auto_rows.append([fname, best])

# ====== CSVに追記 ======
auto_df = pd.DataFrame(auto_rows, columns=["filename", "tag"])
result_df = pd.concat([df, auto_df], ignore_index=True)

result_df.to_csv(CSV_PATH, index=False, encoding="utf-8")

print("✨ AIタグ付けが完了しました！")
print("data.csv に結果を上書きしました。")
