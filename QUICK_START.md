# ⚡ QUICK START - Nächste Session

## 🎯 SOFORT LOSLEGEN

### 1. Dependencies installieren (5 Minuten)
```bash
cd /srv/bike-server
pip install --break-system-packages flask flask-cors werkzeug
```

### 2. Server starten (1 Kommando)
```bash
cd /srv/bike-server && python3 app.py
```

### 3. Testen (im Browser)
- Dashboard: http://localhost:5000
- API-Test: http://localhost:5000/ping

### 4. App verbinden
1. App öffnen → Einstellungen
2. Server-IP: `hostname -I` (erste IP nehmen)
3. Port: 5000
4. Speichern

### 5. Test-Auftrag erstellen
- In der App einen neuen Auftrag anlegen
- Hochladen
- Im Dashboard sollte er erscheinen!

---

## 🔥 FALLS PROBLEME

### Server startet nicht:
```bash
# Prüfe welcher Port belegt ist:
sudo netstat -tulpn | grep 5000

# Töte alten Prozess falls nötig:
sudo kill -9 $(sudo lsof -t -i:5000)
```

### Netzwerk funktioniert nicht:
```bash
# DNS fixen:
echo "nameserver 8.8.8.8" | sudo tee /etc/resolv.conf

# Nochmal probieren:
pip install --break-system-packages flask flask-cors werkzeug
```

### App verbindet sich nicht:
```bash
# Firewall prüfen:
sudo ufw status

# Falls aktiv, Port freigeben:
sudo ufw allow 5000
```

---

## 📋 BACKUP VOR START

```bash
# Sicherheitskopie erstellen:
cd /srv
tar -czf bike-server-backup-$(date +%Y%m%d).tar.gz bike-server/
```

---

## 🎓 FÜR DIE KI

### Kontext für nächste Session:
1. **Server ist fertig programmiert** in `/srv/bike-server/`
2. **Android-App** in `BikeWorkshopApp-master.zip` (hochladen!)
3. **Handoff-Dokument** in `/srv/bike-server/HANDOFF.md`
4. **Ziel:** Server starten, App verbinden, erstes Testing

### Wichtige Dateien:
- `/srv/bike-server/app.py` - Haupt-Server
- `/srv/bike-server/api/auftraege.py` - Auftrags-Endpoints
- `/srv/bike-server/static/dashboard.html` - Dashboard
- `/srv/bike-server/storage/json_store.py` - Datenspeicherung

### Nächste Aufgaben:
1. Server zum Laufen bringen
2. Ersten Auftrag von App hochladen
3. Dashboard testen
4. Features ergänzen (Archiv, Abgeholt-Status)
5. Leihrad-System planen

---

**WICHTIG:** ZIP mit App + HANDOFF.md + Server-Backup hochladen!
