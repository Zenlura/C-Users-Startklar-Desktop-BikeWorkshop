# 🚴 BIKE WORKSHOP SERVER

**Maßgeschneidertes Backend für die Android-App**  
**Stand: 28.01.2026 - READY TO START**

---

## 📦 WAS IST DAS?

Ein **einfacher, benutzerfreundlicher Server** für eure Fahrradwerkstatt:
- ✅ Auftrags-Verwaltung mit Ampel-Status
- ✅ Fotos hochladen & verwalten
- ✅ Preisliste für Artikel & Reparaturen
- ✅ Modernes Web-Dashboard (keine IT-Kenntnisse nötig!)
- ✅ Erweiterbar für Leihräder, Inventur, etc.

**Perfekt für:** Kleine Teams, nicht-IT-affine Nutzer, öffentlicher Dienst

---

## 🎯 FEATURES

### Für die Android-App:
- Aufträge hochladen (mit Fotos)
- Status synchronisieren
- Preisliste abrufen
- Offline-Fähig (Sync später)

### Für das Dashboard:
- Alle Aufträge auf einen Blick
- Filter nach Status (Offen/In Arbeit/Fertig)
- Details ansehen (Fotos, Artikel, etc.)
- Statistiken (Anzahl Aufträge pro Status)
- Auto-Refresh alle 30 Sekunden

---

## 🚀 INSTALLATION

### Voraussetzungen:
- Ubuntu 24 (läuft schon ✅)
- Python 3 (sollte installiert sein ✅)
- Internet (für pip install)

### Schritt 1: Dependencies
```bash
cd /srv/bike-server
pip install --break-system-packages flask flask-cors werkzeug
```

### Schritt 2: Starten
```bash
cd /srv/bike-server
python3 app.py
```

**ODER mit dem Start-Script:**
```bash
cd /srv/bike-server
./start.sh
```

### Schritt 3: Testen
- Browser: http://localhost:5000
- API: http://localhost:5000/ping

---

## 📱 APP VERBINDEN

1. **Laptop-IP herausfinden:**
   ```bash
   hostname -I
   ```
   Erste IP nehmen (z.B. 192.168.x.x)

2. **In der App:**
   - Einstellungen öffnen
   - Server-IP: Die IP von oben
   - Server-Port: 5000
   - Speichern

3. **Testen:**
   - Neuen Auftrag erstellen
   - Hochladen
   - Im Dashboard sollte er erscheinen!

---

## 📂 STRUKTUR

```
/srv/bike-server/
├── app.py                  # Server-Hauptdatei
├── start.sh                # Start-Script
├── requirements.txt        # Python-Pakete
├── HANDOFF.md              # Vollständige Dokumentation
├── QUICK_START.md          # Schnellstart-Anleitung
│
├── api/                    # API-Endpunkte
│   ├── auftraege.py        # Auftrags-Verwaltung
│   ├── preisliste.py       # Preisliste
│   └── status.py           # Server-Status
│
├── storage/                # Datenspeicherung
│   └── json_store.py       # JSON-Dateien
│
├── static/                 # Web-Dashboard
│   └── dashboard.html      # Browser-Oberfläche
│
└── data/                   # Gespeicherte Daten
    ├── auftraege/          # Auftrag-JSONs
    ├── photos/             # Hochgeladene Fotos
    └── preisliste/         # Preisliste
```

---

## 🔌 API-ÜBERSICHT

### App-Endpoints:
```
GET  /ping                      # Server-Test
GET  /status                    # Server-Info
POST /upload/auftrag            # Auftrag hochladen
GET  /sync-status/<nummer>      # Status abrufen
GET  /preisliste                # Preisliste laden
```

### Dashboard-Endpoints:
```
GET  /api/auftraege                   # Alle Aufträge
GET  /api/auftraege/<nummer>          # Details
PUT  /api/auftraege/<nummer>/status   # Status ändern
```

---

## 🛠️ FEHLERBEHEBUNG

### Problem: Server startet nicht
```bash
# Port belegt?
sudo netstat -tulpn | grep 5000

# Alten Prozess killen:
sudo kill -9 $(sudo lsof -t -i:5000)
```

### Problem: App verbindet sich nicht
```bash
# Firewall prüfen:
sudo ufw status

# Port freigeben:
sudo ufw allow 5000

# IP nochmal checken:
hostname -I
```

### Problem: Dashboard lädt nicht
- Browser-Cache leeren (Strg+Shift+R)
- Richtige URL: http://localhost:5000 (kein https!)
- Server-Logs ansehen (im Terminal wo der Server läuft)

---

## 💾 BACKUP

### Komplett-Backup erstellen:
```bash
cd /srv
tar -czf backup-$(date +%Y%m%d).tar.gz bike-server/
```

### Backup wiederherstellen:
```bash
cd /srv
tar -xzf backup-20260128.tar.gz
```

---

## 🔄 AUTO-START (Optional)

Um den Server automatisch beim Boot zu starten:

1. **Systemd Service erstellen:**
```bash
sudo nano /etc/systemd/system/bike-workshop.service
```

2. **Inhalt:**
```ini
[Unit]
Description=Bike Workshop Server
After=network.target

[Service]
Type=simple
User=zenlura
WorkingDirectory=/srv/bike-server
ExecStart=/usr/bin/python3 /srv/bike-server/app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

3. **Aktivieren:**
```bash
sudo systemctl enable bike-workshop
sudo systemctl start bike-workshop
```

---

## 📈 NÄCHSTE SCHRITTE

### Phase 1: Basis (FERTIG ✅)
- [x] Backend programmiert
- [x] Dashboard erstellt
- [x] API-Endpoints definiert
- [ ] Server gestartet & getestet
- [ ] App verbunden

### Phase 2: Features
- [ ] Aufträge archivieren
- [ ] "Abgeholt"-Status
- [ ] Dashboard-Login (optional)
- [ ] Leihrad-Verwaltung
- [ ] Inventur-System

### Phase 3: Polish
- [ ] Reporting (PDF-Export)
- [ ] Statistiken erweitern
- [ ] Mobile-Dashboard (responsive)
- [ ] Backup-Automatisierung

---

## 📞 SUPPORT

### Logs ansehen:
```bash
# Server-Logs (im Terminal wo der Server läuft)
# Oder wenn als Service läuft:
sudo journalctl -u bike-workshop -f
```

### Debug-Modus:
Im `app.py` ist `debug=True` aktiviert → detaillierte Fehler-Ausgaben

---

## 🎓 TECHNISCHE DETAILS

### Tech-Stack:
- **Backend:** Python 3 + Flask
- **Frontend:** Vanilla HTML/CSS/JS (kein Framework!)
- **Storage:** JSON-Dateien (einfach, transparent)
- **API:** REST mit JSON

### Warum KEIN Odoo?
- ✅ Odoo = Overkill für 11 Nutzer
- ✅ Eigenes System = viel einfacher
- ✅ Maßgeschneidert = genau was ihr braucht
- ✅ Erweiterbar = Features nach Bedarf

### Warum JSON-Dateien statt Datenbank?
- ✅ Einfach zu verstehen
- ✅ Einfach zu sichern (einfach Ordner kopieren)
- ✅ Kein DB-Server nötig
- ✅ Ausreichend für eure Größe
- ⚠️ Später auf DB umstellen wenn nötig (PostgreSQL)

---

## ✅ CHECKLISTE

### Installation:
- [ ] Python3 vorhanden
- [ ] pip funktioniert
- [ ] Flask installiert
- [ ] Server startet

### Testing:
- [ ] Dashboard erreichbar
- [ ] API antwortet (/ping)
- [ ] Test-Auftrag hochgeladen
- [ ] Auftrag im Dashboard sichtbar

### Produktion:
- [ ] Laptop am Strom
- [ ] Hotspot konfiguriert
- [ ] App auf allen Geräten installiert
- [ ] Alle Nutzer geschult

---

## 🎉 FERTIG!

Dein maßgeschneidertes Bike-Workshop-System ist bereit!

**Fragen?** Lies die HANDOFF.md für alle Details!  
**Probleme?** Siehe QUICK_START.md für schnelle Lösungen!

**Viel Erfolg! 🚴‍♂️🔧**
