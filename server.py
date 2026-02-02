import os
import sys
import threading
import time
import webbrowser
from flask import Flask, send_file

app = Flask(__name__)

# Çalışma klasörü = exe’nin bulunduğu klasör
if getattr(sys, 'frozen', False):
    BASE_PATH = os.path.dirname(sys.executable)
else:
    BASE_PATH = os.path.dirname(os.path.abspath(__file__))

def get_path(filename):
    return os.path.join(BASE_PATH, filename)

@app.route('/')
def index():
    return send_file(get_path('index.html'))

@app.route('/style.css')
def css():
    return send_file(get_path('style.css'))

@app.route('/<file>')
def files(file):
    return send_file(get_path(file))

def run_app():
    app.run(port=8080)

# Serveri thread ile başlat
threading.Thread(target=run_app, daemon=True).start()

# Tarayıcıyı aç (1 saniye bekle)
time.sleep(1)
webbrowser.open("http://localhost:8080")

# Sonsuz döngü
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
