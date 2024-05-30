import sqlite3

# 連接到 SQLite 資料庫（如果資料庫不存在，會自動創建）
conn = sqlite3.connect('geckos_recognition.db')
cursor = conn.cursor()

# 創建 Breeds 表
cursor.execute('''
CREATE TABLE IF NOT EXISTS Geckos (
    GeckoID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    Description TEXT
)
''')

# 創建 GeckosImages 表
cursor.execute('''
CREATE TABLE IF NOT EXISTS GeckosImages (
    ImageID INTEGER PRIMARY KEY AUTOINCREMENT,
    GeckoID INTEGER,
    ImageURL TEXT,
    FOREIGN KEY (GeckoID) REFERENCES Geckos (GeckosID)
)
''')

# 插入測試數據到 Geckos 表
cursor.execute('''
INSERT INTO Geckos (Name, Description) VALUES
('普通肥尾', '肥尾守宮最普通的相貌，分別是深褐色和橘化的體色'),
('立可白 Whiteout', '在外表上有塗改的樣態，類似立可白在上面塗改的感覺，故取名立可白，可以與每一個肥尾基因融合，為顯性基因遺傳。'),
('Oreo奧利奧', '是一種抑制紅色與黃色基因控制的性狀，所以外表完全不同於一般的棕色肥尾，2008年誕生的品系。為隱性基因遺傳。'),
('橘白化 amel', '此肥尾守宮由不同色度的橙色、黃色、桃色等暖色調橫斑覆蓋在淺色身體上，隱性基因遺傳。'),
('焦糖白化Caramel Albino', '名為焦糖白化，但他們跟橘白一樣不是真正的白化，是橘白化分離出來的一個基因，通常焦糖顏色較深，具有濃郁且多變化的焦糖／棕褐色形成分成非常美麗的對比，是隱性基因。於2007年由URBAN發現並命名。'),
('無紋 partternless', '顧名思義，背部沒有橫帶斑紋的隱性基因，身體和尾巴的紋路消退，在單一無紋基因的情況下，無紋表現幾乎沒有紋路，顏色可以表現為深棕色或淡褐色。此基因可以結合別的改變顏色的基因結合產生出相當迷人的花色，產生多變花紋。'),
('Ghost幽靈', '2008年產生了幽靈肥尾，這個基因使得黑色素極度減少，但是並不能完全的消除。極端個體可以表現出鮮豔的淡紫色，同樣也是隱性遺傳基因。'),
('祖魯zulu', '2009年產生的變異，背上的直線閃電紋形成了類似肥尾守宮原產地土著捕獵工具”祖魯”的矛頭而得名，同樣是隱性基因遺傳。');
''')

# 插入測試數據到 GeckosImages 表
cursor.execute('''
INSERT INTO GeckosImages (GeckoID, ImageURL) VALUES
(1, '/static/image/geckos/normal.jpeg'),
(1, '/static/image/geckos/normal_strip.jpg'),
(2, '/static/image/geckos/WO1.jpg'),
(2, '/static/image/geckos/WO2.jpg'),
(2, '/static/image/geckos/WO3.jpg'),
(3, '/static/image/geckos/oreo1.jpg'),
(3, '/static/image/geckos/oreo2.jpg'),
(4, '/static/image/geckos/amel1.jpg'),
(4, '/static/image/geckos/amel2.jpg'),
(5, '/static/image/geckos/caramel1.jpg'),
(5, '/static/image/geckos/caramel2.jpg'),
(6, '/static/image/geckos/partternless1.jpg'),
(6, '/static/image/geckos/partternless2.jpg'),
(7, '/static/image/geckos/Ghost1.jpg'),
(7, '/static/image/geckos/Ghost2.jpg'),
(8, '/static/image/geckos/zulu1.jpg'),
(8, '/static/image/geckos/zulu2.jpg');
''')

# 保存更改並關閉連接
conn.commit()
conn.close()
