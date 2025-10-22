from flask import Flask, render_template, request, redirect, url_for, jsonify
import pytesseract
import cv2
from googletrans import Translator
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'

@app.route('/')
def index():
    return render_template('index.html')

def translate_detected_text(text, src_lang="te", dest_lang="en"):
    translator = Translator()
    translation = translator.translate(text, src=src_lang, dest=dest_lang)
    return translation.text

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    
    if file.filename == '':
        return redirect(request.url)
    
    if file:
        upload_dir = app.config['UPLOAD_FOLDER']
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir)
        
        lang = "tel"
        file_path = os.path.join(upload_dir, file.filename)
        file.save(file_path)

        img = cv2.imread(file_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        try:
            detected_text = ''.join(pytesseract.image_to_string(img, lang=lang)).replace("\n", "").strip()
            
            if detected_text:
                translation = translate_detected_text(detected_text)
                os.remove(file_path)
                return render_template('index.html', detected_text=detected_text, translation=translation)
            else:
                os.remove(file_path)
                return render_template('index.html', error="No text detected in image.")
                
        except Exception as e:
            if os.path.exists(file_path):
                os.remove(file_path)
            return render_template('index.html', error=f"Error processing image: {str(e)}")
    
    return redirect(url_for('index'))

@app.route('/clear', methods=['POST'])
def clear():
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)