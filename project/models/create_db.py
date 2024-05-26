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
('橘白化 amel', '此肥尾守宮由不同色度的橙色、黃色、桃色等暖色調橫斑覆蓋在淺色身體上，隱性基因遺傳。')
''')

# 插入測試數據到 GeckosImages 表
cursor.execute('''
INSERT INTO GeckosImages (GeckoID, ImageURL) VALUES
(1, '/static/image/geckos/normal.jpeg'),
(1, '/static/image/geckos/normal_strip.jpg'),
(2, '/static/image/geckos/orangewhite.jpg'),
(2, '/static/image/geckos/orangewhite_strip.jpg')
''')

# 保存更改並關閉連接
conn.commit()
conn.close()
