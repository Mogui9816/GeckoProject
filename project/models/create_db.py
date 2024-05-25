import sqlite3

# 連接到 SQLite 資料庫（如果資料庫不存在，會自動創建）
conn = sqlite3.connect('breed_recognition.db')
cursor = conn.cursor()

# 創建 Breeds 表
cursor.execute('''
CREATE TABLE IF NOT EXISTS Breeds (
    BreedID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    Description TEXT
)
''')

# 創建 BreedImages 表
cursor.execute('''
CREATE TABLE IF NOT EXISTS BreedImages (
    ImageID INTEGER PRIMARY KEY AUTOINCREMENT,
    BreedID INTEGER,
    ImageURL TEXT,
    FOREIGN KEY (BreedID) REFERENCES Breeds (BreedID)
)
''')

# 插入測試數據到 Breeds 表
cursor.execute('''
INSERT INTO Breeds (Name, Description) VALUES
('拉布拉多犬', '拉布拉多犬是一種性格溫和、活潑且聰明的狗狗，適合作為導盲犬、搜救犬等工作犬。'),
('波斯貓', '波斯貓擁有長毛和溫柔的性格，深受寵物愛好者的喜愛。')
''')

# 插入測試數據到 BreedImages 表
cursor.execute('''
INSERT INTO BreedImages (BreedID, ImageURL) VALUES
(1, '/static/images/labrador1.jpg'),
(1, '/static/images/labrador2.jpg'),
(1, '/static/images/labrador3.jpg'),
(2, '/static/images/persian1.jpg'),
(2, '/static/images/persian2.jpg')
''')

# 保存更改並關閉連接
conn.commit()
conn.close()
