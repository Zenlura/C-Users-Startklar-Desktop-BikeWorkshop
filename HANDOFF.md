# BIKE WORKSHOP SERVER - HANDOFF DOKUMENT
**Erstellt: 28.01.2026**  
**Status: Backend & Dashboard fertig, Installation ausstehend**

---

## 🎯 PROJEKT-ÜBERSICHT

### Was haben wir?
- **Android-App** (Kotlin/Jetpack Compose) - läuft bereits
- **Backend-Server** (Python/Flask) - fertig programmiert, noch nicht gestartet
- **Dashboard** (HTML/JS) - moderne Browser-Oberfläche

### Was macht die App?
- Auftrags-Management (Status: Offen / In Bearbeitung / Fertig)
- Fotos zu Aufträgen hochladen
- Preisliste laden (Kategorien + Artikel)
- OCR/Scanner für Dokumente
- StVZO-Checklisten
- Rad-Builder (Speichen, Patterns, etc.)

### Zukünftige Features:
- Leihrad-Verwaltung
- Inventur
- Eventuell Rechnungen/Kundenverwaltung

---

## 📁 VERZEICHNIS-STRUKTUR

```
/srv/bike-server/
├── app.py                  # Haupt-Server (Flask)
├── start.sh                # Start-Script (chmod +x bereits gesetzt)
├── requirements.txt        # Python-Dependencies
│
├── api/                    # API-Endpoints
│   ├── __init__.py
│   ├── auftraege.py        # Auftrags-Verwaltung
│   ├── preisliste.py       # Artikel & Kategorien
│   └── status.py           # Ping & Server-Status
│
├── storage/                # Datenspeicherung
│   ├── __init__.py
│   └── json_store.py       # JSON-basierte Speicherung
│
├── static/                 # Frontend
│   └── dashboard.html      # Web-Dashboard
│
└── data/                   # Daten (wird beim Start erstellt)
    ├── auftraege/          # JSON-Dateien der Aufträge
    ├── photos/             # Fotos (nach Auftragsnummer sortiert)
    └── preisliste/         # Preisliste.json
```

---

## 🔌 API-ENDPOINTS

### Für die Android-App:
```
GET  /ping                      → Server-Ping-Test
GET  /status                    → Server-Status-Info
POST /upload/auftrag            → Auftrag hochladen (Multipart: JSON + Fotos)
GET  /sync-status/<nummer>      → Status eines Auftrags abrufen
GET  /preisliste                → Preisliste mit Kategorien & Artikeln
```

### Für das Dashboard:
```
GET  /api/auftraege                     → Liste alle Aufträge
GET  /api/auftraege/<nummer>            → Details eines Auftrags
PUT  /api/auftraege/<nummer>/status     → Status ändern
PUT  /api/preisliste                    → Preisliste aktualisieren
POST /api/preisliste/artikel            → Neuen Artikel hinzufügen
POST /api/preisliste/kategorie          → Neue Kategorie hinzufügen
```

---

## 🚀 INSTALLATION & START

### 1. Dependencies installieren
```bash
cd /srv/bike-server
pip install --break-system-packages flask flask-cors werkzeug
```

**ODER mit virtuellem Environment (empfohlen):**
```bash
cd /srv/bike-server
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Server starten
```bash
# Mit Start-Script (einfachste Methode):
cd /srv/bike-server
./start.sh

# ODER manuell:
cd /srv/bike-server
python3 app.py
```

### 3. Testen
- **Dashboard:** http://localhost:5000
- **API-Test:** http://localhost:5000/ping
- **Von Android:** http://<LAPTOP-IP>:5000

### 4. Laptop-IP herausfinden
```bash
hostname -I | awk '{print $1}'
```

---

## 📱 ANDROID-APP KONFIGURIEREN

In der App-Einstellungen:
- **Server-IP:** Die IP von `hostname -I`
- **Server-Port:** 5000
- **Auto-Sync:** Optional aktivieren

---

## 🔥 BEKANNTE PROBLEME

### Problem 1: Docker zu langsam
- **Status:** Odoo-Images ziehen extrem langsam (Docker Hub Rate Limit?)
- **Lösung:** Eigenes Backend gebaut (kein Odoo mehr nötig!)

### Problem 2: Netzwerk-Probleme
- **Status:** pip kann manchmal keine Pakete laden
- **Lösung:** 
  - Netzwerk checken
  - Eventuell DNS ändern: `sudo nano /etc/resolv.conf` → `nameserver 8.8.8.8`
  - Oder manuell Pakete installieren wenn Netz wieder da ist

---

## 📋 DATEN-STRUKTUR

### Auftrag (JSON)
```json
{
  "auftragsnummer": "2026-001",
  "status": "IN_BEARBEITUNG",
  "scanDate": "2026-01-28T20:00:00",
  "confidence": 0.95,
  "sections": [
    {
      "title": "Reparatur",
      "items": [
        {
          "label": "Bremsen einstellen",
          "additionalText": "Vorne und hinten",
          "checkboxes": [{"isChecked": true, "source": "MANUAL"}],
          "photos": [
            {
              "filepath": "photo_123.jpg",
              "timestamp": "2026-01-28T20:05:00",
              "description": "Vor der Reparatur"
            }
          ]
        }
      ]
    }
  ],
  "ausgewaehlteArtikel": [
    {
      "id": "art_1",
      "name": "Bremsbeläge",
      "preis": 25.0,
      "kategorie": "Ersatzteile",
      "anzahl": 2
    }
  ]
}
```

### Preisliste (JSON)
```json
{
  "success": true,
  "kategorien": [
    {"id": "kat_1", "name": "Reparatur"},
    {"id": "kat_2", "name": "Ersatzteile"}
  ],
  "artikel": [
    {
      "id": "art_1",
      "name": "Reifenwechsel",
      "preis": 15.0,
      "kategorie_id": "kat_1"
    }
  ]
}
```

---

## 🔧 NÄCHSTE SCHRITTE

### Sofort:
1. ✅ Backend fertig programmiert
2. ⏳ Dependencies installieren (wenn Netz funktioniert)
3. ⏳ Server starten & testen
4. ⏳ App verbinden & testen

### Später:
1. **Features ergänzen:**
   - Aufträge auf "Abgeholt" setzen
   - Archiv-Funktion
   - Leihrad-Verwaltung
   - Inventur-System

2. **Verbesserungen:**
   - Auto-Start beim Boot (systemd service)
   - Backup-System
   - Login für Dashboard (optional)
   - Zweiten Server auf anderem Laptop spiegeln

3. **Polish:**
   - App-UI verbessern
   - Dashboard erweitern
   - Reporting-Features

---

## 💡 WICHTIGE HINWEISE

### Für nicht-IT-affine Nutzer:
- **Dashboard ist SEHR einfach:** Nur Browser öffnen → fertig
- **Keine komplexe Software:** Kein Odoo, kein Login-Chaos
- **Ampel-System:** Rot = Offen, Gelb = In Arbeit, Grün = Fertig
- **Auto-Refresh:** Dashboard aktualisiert sich alle 30 Sekunden

### Berechtigungen:
- Server läuft als normaler User (zenlura)
- Keine Root-Rechte nötig nach Installation
- Daten in `/srv/bike-server/data/`

### Backup:
```bash
# Einfaches Backup aller Daten:
tar -czf backup_$(date +%Y%m%d).tar.gz /srv/bike-server/data/
```

---

## 📞 FEHLERBEHEBUNG

### Server startet nicht:
```bash
# Logs ansehen:
cd /srv/bike-server
python3 app.py

# Port prüfen:
sudo netstat -tulpn | grep 5000
```

### App kann sich nicht verbinden:
1. Firewall prüfen: `sudo ufw status`
2. IP prüfen: `hostname -I`
3. Ping testen: `ping <LAPTOP-IP>` vom Handy

### Dashboard lädt nicht:
1. Browser-Cache leeren
2. Server-Logs ansehen
3. Richtige URL: http://localhost:5000 (nicht https!)

---

## 📦 DATEIEN FÜR NÄCHSTE SESSION

### Was mitnehmen:
1. **Dieses Handoff-Dokument**
2. **BikeWorkshopApp-master.zip** (aktuelle App)
3. **Server-Code:** `/srv/bike-server/` komplett

### Backup erstellen:
```bash
cd /srv
tar -czf bike-server-backup.tar.gz bike-server/
# Dann bike-server-backup.tar.gz irgendwo sicher speichern
```

---

## ✅ CHECKLISTE FÜR START

- [ ] Python3 installiert
- [ ] pip funktioniert
- [ ] Dependencies installiert (flask, flask-cors, werkzeug)
- [ ] Server startet ohne Fehler
- [ ] Dashboard erreichbar (http://localhost:5000)
- [ ] API antwortet (/ping gibt "pong" zurück)
- [ ] App-IP konfiguriert
- [ ] Erster Test-Auftrag von App hochgeladen
- [ ] Auftrag erscheint im Dashboard

---

## 🎓 WAS GELERNT?

### Technisch:
- Flask REST API aufbauen
- JSON-basierte Datenspeicherung
- Multipart File-Upload handhaben
- Moderne responsive HTML-Dashboards

### Projekt-Management:
- Von Odoo-Overkill zu maßgeschneiderter Lösung
- Modular & erweiterbar bauen
- An Nutzer (nicht-IT-Leute) denken
- Keep it simple!

---

**Ende des Handoffs. Viel Erfolg! 🚀**
