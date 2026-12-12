# 守宮品種辨識網 GeckoProject

大學專題：上傳一張守宮照片，自動辨識肥尾守宮的品系，並連結到品種圖鑑。

> 目前僅支援肥尾守宮（Fat-tailed Gecko）辨識，共 39 個品系類別。

## 功能

- 上傳守宮照片，模型回傳預測的品系名稱（目前為 Top-1 預測）
- 品種圖鑑：點進 `/gecko/<id>` 可查看品系介紹與圖片（資料庫目前收錄 8 個品系、17 張圖片）
- 首頁有飼養提醒（注意溫度與濕度）

## 技術

| 部分 | 說明 |
| --- | --- |
| 後端 | Python + Flask |
| 模型 | PyTorch，ResNet152（ImageNet 預訓練權重），最後一層改為 39 類輸出，Dropout 0.5 |
| 推論前處理 | Resize 至 224×224，ImageNet mean / std 正規化 |
| 訓練資料增強 | Resize 至 300×300、隨機水平翻轉、隨機旋轉 15° |
| 訓練設定 | 70% 訓練 / 15% 驗證 / 15% 測試，batch size 16，SGD（lr 0.001、momentum 0.9、weight decay 0.0005），CrossEntropyLoss |
| 資料庫 | SQLite（`geckos_recognition.db`，`Geckos`、`GeckosImages` 兩張表） |
| 前端 | HTML / CSS / JavaScript（Flask templates + static） |
| 資料集管理 | DVC（`geckos.dvc`，資料集約 72 MB、199 個檔案） |

## 專案結構

```text
.
├── geckos.zip            # 資料集壓縮檔（另以 DVC 追蹤，見 geckos.dvc）
├── geckos.dvc            # DVC 資料集描述檔
└── project/
    ├── app.py            # Flask 主程式：/、/predict、/gecko/<id>、404 處理
    ├── geckos_recognition.db
    ├── models/
    │   ├── resnet152.py     # ResNet152 模型定義 + 訓練 / 評估主程式
    │   ├── train_v1.py      # 舊版訓練程式（CNN，已註解，僅供參考）
    │   ├── model_file.py    # 舊版 DeepWideCNN 模型定義
    │   ├── create_db.py     # 建立 SQLite 資料庫與測試資料
    │   └── get_class_name.py
    ├── templates/        # index.html、predict.html、gecko.html 等
    └── static/           # css / js / image
```

`model.pth`（訓練好的權重）因檔案較大，未上傳至 GitHub，見下方說明。

## 安裝

需求：Python 3.9+（建議 3.10），建議使用虛擬環境。

```bash
git clone https://github.com/Mogui9816/GeckoProject.git
cd GeckoProject

python -m venv venv
source venv/bin/activate        # Windows：venv\Scripts\activate

pip install flask torch torchvision pillow tqdm
```

> 本專案目前沒有 `requirements.txt`，建議之後補上並釘住版本（例如 `pip freeze > requirements.txt`）。

## 訓練模型

資料集目錄結構為兩層：`geckos/<大類>/<品系>/<圖片>`，由 `HierarchicalImageFolder` 依目錄自動建立類別對照表。

```bash
cd project
# 先把資料集放到 models/resnet152.py 指定的路徑，或自行修改 root_dir
python -m models.resnet152
```

訓練完成後會在執行目錄產生 `model.pth`。

> 注意：`models/resnet152.py`、`models/train_v1.py`、`models/get_class_name.py` 目前寫死本機絕對路徑（例如 `/home/mogui/Desktop/geckoweb/geckos`），在別台電腦執行前請先改成相對路徑或參數。

## 執行網站

```bash
cd project
# 確認 project/ 目錄下有 model.pth 與 geckos_recognition.db
python app.py
```

瀏覽器開啟 http://localhost:5000

路由：

| 路由 | 說明 |
| --- | --- |
| `/` | 首頁 |
| `/predict` | 上傳圖片並辨識（GET 顯示表單，POST 回傳結果） |
| `/gecko/<id>` | 品種圖鑑頁 |
| `/index2` | 備用首頁 |

## 已知限制 / 待改進

1. **權重檔缺失**：`model.pth` 被 `.gitignore` 排除，別人 clone 下來無法直接執行，需自行訓練或另外提供權重。
2. **圖鑑覆蓋率不足**：分類器有 39 類，但資料庫圖鑑目前只有 8 個品系，許多預測結果點進去會沒有對應介紹。
3. **僅 Top-1 預測**：目前只回傳最可能的一個品系，尚未顯示 Top-3 與信心分數。
4. **訓練與推論尺寸不一致**：訓練用 300×300，推論用 224×224。
5. **安全性**：`app.py` 的 `SECRET_KEY` 寫死在程式碼中，且以 `debug=True`、`host="0.0.0.0"` 啟動，僅適合本機開發，不適合直接對外公開部署。
6. 建議清理：`__pycache__`、`.DS_Store`、`.idea/` 不應進版本控管；`train_v1.py` 內大量已註解的舊程式碼建議移除或移至分支。
