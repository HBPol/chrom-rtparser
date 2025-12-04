import os
import shutil
import pandas as pd
from flask import Blueprint, request, jsonify, render_template, current_app
from werkzeug.utils import secure_filename
from app.parser import parse_csv

main = Blueprint('main', __name__)


@main.route('/')
def index():
    return render_template('index.html')


@main.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')
    if not file:
        return jsonify({'name': 'None', 'valid': False, 'errors': 'No file uploaded'})

    filename = secure_filename(file.filename)
    if '.' not in filename or filename.rsplit('.', 1)[1].lower() != 'csv':
        return jsonify({'name': filename, 'valid': False, 'errors': 'Invalid file type'})

    save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    file.save(save_path)
    try:
        df = pd.read_csv(save_path, nrows=10)
        headers = set(df.columns)
        required = current_app.config['REQUIRED_HEADERS']
        if not required.issubset(headers):
            missing = required - headers
            raise ValueError(f"Missing headers: {missing}")
        return jsonify({'name': filename, 'valid': True, 'errors': ''})
    except Exception as e:
        return jsonify({'name': filename, 'valid': False, 'errors': str(e)})


@main.route('/delete_file', methods=['POST'])
def delete_file():
    filename = request.json['filename']
    path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(path):
        os.remove(path)
    return '', 204


@main.route('/reset', methods=['POST'])
def reset():
    folder = current_app.config['UPLOAD_FOLDER']
    shutil.rmtree(folder)
    os.makedirs(folder, exist_ok=True)
    return '', 204


@main.route('/parse')
def parse_all():
    summaries = []
    folder = current_app.config['UPLOAD_FOLDER']
    for filename in os.listdir(folder):
        try:
            df = pd.read_csv(os.path.join(folder, filename))
            for sample_name in df['SampleName'].dropna().unique():
                summary = parse_csv(df, sample_name)
                # summary['Source File'] = filename
                summaries.append(summary)
        except Exception:
            continue
    return jsonify(summaries)
