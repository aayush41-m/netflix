from flask import Flask, send_from_directory, abort
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    return send_from_directory(os.path.join(BASE_DIR, 'templete'), 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    # Try root directory first
    root_path = os.path.join(BASE_DIR, filename)
    if os.path.exists(root_path) and os.path.isfile(root_path):
        return send_from_directory(BASE_DIR, filename)

    # Try image directory
    image_path = os.path.join(BASE_DIR, 'image', filename)
    if os.path.exists(image_path) and os.path.isfile(image_path):
        return send_from_directory(os.path.join(BASE_DIR, 'image'), filename)

    abort(404)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
