from flask import Flask, request, send_file
import cv2
import numpy as np
import tempfile

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Photo-to-Sketch API is running!"

@app.route('/sketch', methods=['POST'])
def sketch():
    if 'image' not in request.files:
        return "No image file found", 400
    file = request.files['image']

    file_bytes = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5,5), 0)
    edges = cv2.Canny(blur, 30, 80)
    sketch = 255 - edges

    temp = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
    cv2.imwrite(temp.name, sketch)
    return send_file(temp.name, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080)
