#!/bin/bash
# Bike Workshop Server - Start Script

echo "🚴 Bike Workshop Server wird gestartet..."
echo ""

# Prüfen ob Python installiert ist
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 nicht gefunden!"
    echo "Installiere mit: sudo apt install python3 python3-pip"
    exit 1
fi

# Ins richtige Verzeichnis wechseln
cd /srv/bike-server

# Dependencies installieren (falls noch nicht vorhanden)
if [ ! -d "venv" ]; then
    echo "📦 Erstelle virtuelle Umgebung..."
    python3 -m venv venv
fi

echo "📦 Aktiviere virtuelle Umgebung..."
source venv/bin/activate

echo "📦 Installiere Abhängigkeiten..."
pip install -q -r requirements.txt

echo ""
echo "✅ Server bereit!"
echo ""
echo "📱 API läuft auf: http://0.0.0.0:5000"
echo "🌐 Dashboard: http://localhost:5000"
echo "🔗 Vom Handy: http://$(hostname -I | awk '{print $1}'):5000"
echo ""
echo "⏸️  Stoppen mit: Strg+C"
echo ""

# Server starten
python3 app.py
