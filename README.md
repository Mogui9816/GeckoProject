# 肥尾守宮品系辨識與圖鑑

我很喜歡肥尾守宮，也發現新手光看品系名稱，很難知道該看哪裡。拿「橘白」和「橘白直線」來說，兩隻的花色很像，放在一起比對時，可以先看背上有沒有一條貫穿身體的直線。

所以大學做畢業專題時，我想做一個可以邊看照片、邊查圖鑑的網站。上傳照片後，網站會顯示模型判斷最可能的品系，使用者可以再翻圖鑑，比對花色和背紋。模型只看得到照片裡的外觀，沒辦法判斷隱性基因。

## 我怎麼做這個專題

從整理照片、訓練模型到寫網站，都是我一個人完成的。整理照片時，我先依背上有沒有直線分成兩組，再把各種花色分到對應的品系。

我用 PyTorch 試過自己寫的 CNN、ResNet-152 和 ResNet-50，最後在畢業報告裡用的是 ResNet-50，資料共 273 張照片、27 類。網站用 Flask 接收照片，交給模型辨識。圖鑑的介紹和圖片路徑存在 SQLite，目前收錄了 8 個品系。

這裡保留的是早期的 ResNet-152 版本，當時網站設定了 39 類。後來改用 ResNet-50 的程式沒有上傳，所以這份程式碼無法重現畢業報告的實驗結果。

## 在本機執行

網站啟動時就會載入模型。這裡沒有附上訓練好的 `model.pth`，需要先準備與 [app.py](project/app.py) 的 39 類模型和類別順序相符的權重，放在 `project/model.pth`。

在專案根目錄執行以下指令（macOS 或 Linux）：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd project
python -m flask --app app run
```

開啟 [辨識頁面](http://127.0.0.1:5000/predict) 就可以上傳照片。

### 如果要自己訓練

先解壓縮 `geckos.zip`，把 [resnet152.py](project/models/resnet152.py) 裡的 `root_dir` 改成解壓後的 `geckos` 目錄，再從 `project/` 執行 `python -m models.resnet152`。訓練完成後，程式會在目前目錄寫入 `model.pth`。

壓縮檔裡有 41 個品系資料夾，跟網站的 39 類對不上。訓練程式會依讀取資料夾的順序編號，所以要先記下訓練時的 `dataset.class_to_idx`。使用新權重時，請同步調整 `app.py` 的 `num_classes`，再把編號對回品系名稱，更新 `class_name`。只改類別數，網站仍可能顯示錯誤的品系名稱。
