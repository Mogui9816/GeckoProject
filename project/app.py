from flask import Flask, request,session , url_for, redirect, make_response, render_template,jsonify ,g
import torch
from torchvision.transforms import transforms
from models.model_file import DeepWideCNN
from PIL import Image
import sqlite3


app = Flask(__name__)  # __name__ 代表目前執行的模組
# 設定資料庫
DATABASE = 'geckos_recognition.db'
# 環境設定
app.config['SECRET_KEY'] = 'Mogui'
app.config["TEMPLATES_AUTO_RELOAD"] = True

model = DeepWideCNN(num_classes=41)
model.load_state_dict(torch.load('model.pth'))
model.eval()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()
        
@app.route('/gecko/<int:gecko_id>')
def gecko(gecko_id):
    db = get_db()
    cursor = db.execute('SELECT Name, Description FROM Geckos WHERE GeckoID = ?', (gecko_id,))
    gecko = cursor.fetchone()
    
    cursor = db.execute('SELECT ImageURL FROM GeckosImages WHERE GeckoID = ?', (gecko_id,))
    images = cursor.fetchall()
    
    if gecko:
        return render_template('gecko.html', gecko=gecko, images=images)
    else:
        return 'Gecko not found', 404

@app.route('/favicon.ico')
def favicon():
    return redirect(url_for('static', filename='favicon.ico'))

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=['GET','POST'])
def index1():
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('predict.html', prediction='No file part')

        file = request.files['file']

        if file.filename == '':
            return render_template('predict.html', prediction='No selected file')

        if file:
            # 將文件轉換為圖片對象
            image = Image.open(file)
            # 預處理圖像
            image = transform(image).unsqueeze(0)
            with torch.no_grad():
                output = model(image)
                _, predicted = torch.max(output, 1)
                prediction = predicted.item()

                # 在模板中顯示預測結果
                return render_template('predict.html', prediction=prediction)

    return render_template('predict.html', prediction=None)

@app.route("/index2")
def index2():
    return render_template("index2.html")

@app.errorhandler(404)
def page_not_found(error):
    return make_response(render_template('page_not_found.html', error=error),404)

if __name__ == "__main__":  # 若直接執行本程式才啟動伺服器，若僅被呼叫則不啟動
    app.run(debug=True, port=5000,host="0.0.0.0")
