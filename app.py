#!/usr/bin/env python3
"""
Bike Workshop Server
Hauptserver für die Android-App
"""
from flask import Flask, jsonify
from flask_cors import CORS
import os

# API-Module importieren
from api.auftraege import auftraege_bp
from api.preisliste import preisliste_bp
from api.status import status_bp

app = Flask(__name__, static_folder='static')
CORS(app)  # Erlaube Zugriff von Android-App und Browser

# Blueprints registrieren
app.register_blueprint(auftraege_bp)
app.register_blueprint(preisliste_bp)
app.register_blueprint(status_bp)

# Datenpfade
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

# Dashboard als Standard-Route
@app.route('/')
def dashboard():
    return app.send_static_file('dashboard.html')

if __name__ == '__main__':
    print("🚀 Bike Workshop Server startet...")
    print("📱 API verfügbar unter: http://0.0.0.0:5000")
    print("🌐 Dashboard: http://0.0.0.0:5000")
    print("📋 Stoppen mit: Strg+C")
    app.run(host='0.0.0.0', port=5000, debug=True)
