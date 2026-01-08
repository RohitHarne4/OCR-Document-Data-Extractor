from flask import Flask, render_template, request, redirect, url_for, jsonify
import os
from werkzeug.utils import secure_filename
from ocr_utils import extract_text_from_image, extract_text_from_pdf, extract_data

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/extract', methods=['POST'])
def extract():
    if 'file' not in request.files:
        return redirect(request.url)
    file = request.files['file']
    if file.filename == '':
        return redirect(request.url)
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)

        # OCR processing
        if filename.lower().endswith('.pdf'):
            full_text = extract_text_from_pdf(save_path)
        else:
            full_text = extract_text_from_image(save_path)

        # Extract structured fields
        extracted = extract_data(full_text)

        # 🟢 Debug: print both to terminal
        print("======================================")
        print("RAW OCR TEXT:\n", full_text)
        print("======================================")
        print("EXTRACTED STRUCTURED DATA:\n", extracted)
        print("======================================")

        # Show both in result.html
        return render_template('result.html', extracted=extracted, full_text=full_text)

    return redirect(url_for('index'))


@app.route('/api/extract', methods=['POST'])
def api_extract():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    file = request.files['file']
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)

        # OCR processing
        if filename.lower().endswith('.pdf'):
            full_text = extract_text_from_pdf(save_path)
        else:
            full_text = extract_text_from_image(save_path)

        extracted = extract_data(full_text)

        # 🟢 Return both structured + raw OCR
        return jsonify({'extracted': extracted, 'full_text': full_text})

    return jsonify({'error': 'Invalid file'}), 400


if __name__ == '__main__':
    app.run(debug=True)
