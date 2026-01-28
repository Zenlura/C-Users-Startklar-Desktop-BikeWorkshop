"""
JSON Storage Manager
Speichert Aufträge und Preisliste als JSON-Dateien
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class JsonStorage:
    def __init__(self, base_dir: str = 'data'):
        self.base_dir = base_dir
        self.auftraege_dir = os.path.join(base_dir, 'auftraege')
        self.photos_dir = os.path.join(base_dir, 'photos')
        self.preisliste_file = os.path.join(base_dir, 'preisliste', 'preisliste.json')
        
        # Verzeichnisse erstellen
        os.makedirs(self.auftraege_dir, exist_ok=True)
        os.makedirs(self.photos_dir, exist_ok=True)
        os.makedirs(os.path.dirname(self.preisliste_file), exist_ok=True)
    
    # ========== AUFTRÄGE ==========
    
    def save_auftrag(self, auftrag_data: dict) -> bool:
        """Speichert einen Auftrag"""
        try:
            auftragsnummer = auftrag_data.get('auftragsnummer')
            if not auftragsnummer:
                return False
            
            filepath = os.path.join(self.auftraege_dir, f'auftrag_{auftragsnummer}.json')
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(auftrag_data, f, ensure_ascii=False, indent=2)
            
            return True
        except Exception as e:
            print(f"❌ Fehler beim Speichern: {e}")
            return False
    
    def load_auftrag(self, auftragsnummer: str) -> Optional[dict]:
        """Lädt einen Auftrag"""
        try:
            filepath = os.path.join(self.auftraege_dir, f'auftrag_{auftragsnummer}.json')
            
            if not os.path.exists(filepath):
                return None
            
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"❌ Fehler beim Laden: {e}")
            return None
    
    def list_auftraege(self) -> List[dict]:
        """Liste alle Aufträge (nur Metadaten)"""
        try:
            auftraege = []
            
            for filename in os.listdir(self.auftraege_dir):
                if filename.startswith('auftrag_') and filename.endswith('.json'):
                    filepath = os.path.join(self.auftraege_dir, filename)
                    
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        
                        # Nur wichtige Metadaten
                        auftraege.append({
                            'auftragsnummer': data.get('auftragsnummer'),
                            'status': data.get('status', 'NICHT_BEGONNEN'),
                            'scanDate': data.get('scanDate', ''),
                            'sectionsCount': len(data.get('sections', [])),
                            'gesamtpreis': sum(
                                a.get('preis', 0) * a.get('anzahl', 1) 
                                for a in data.get('ausgewaehlteArtikel', [])
                            )
                        })
            
            # Sortieren nach Datum (neueste zuerst)
            auftraege.sort(key=lambda x: x['scanDate'], reverse=True)
            return auftraege
            
        except Exception as e:
            print(f"❌ Fehler beim Auflisten: {e}")
            return []
    
    def update_status(self, auftragsnummer: str, new_status: str) -> bool:
        """Ändert den Status eines Auftrags"""
        try:
            auftrag = self.load_auftrag(auftragsnummer)
            if not auftrag:
                return False
            
            auftrag['status'] = new_status
            return self.save_auftrag(auftrag)
        except Exception as e:
            print(f"❌ Fehler beim Status-Update: {e}")
            return False
    
    def save_photo(self, auftragsnummer: str, photo_data: bytes, filename: str) -> str:
        """Speichert ein Foto"""
        try:
            auftrag_photo_dir = os.path.join(self.photos_dir, auftragsnummer)
            os.makedirs(auftrag_photo_dir, exist_ok=True)
            
            filepath = os.path.join(auftrag_photo_dir, filename)
            
            with open(filepath, 'wb') as f:
                f.write(photo_data)
            
            return filepath
        except Exception as e:
            print(f"❌ Fehler beim Foto-Speichern: {e}")
            return ""
    
    # ========== PREISLISTE ==========
    
    def load_preisliste(self) -> dict:
        """Lädt die Preisliste"""
        try:
            if not os.path.exists(self.preisliste_file):
                # Standard-Preisliste erstellen
                return self._create_default_preisliste()
            
            with open(self.preisliste_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"❌ Fehler beim Laden der Preisliste: {e}")
            return self._create_default_preisliste()
    
    def save_preisliste(self, preisliste_data: dict) -> bool:
        """Speichert die Preisliste"""
        try:
            with open(self.preisliste_file, 'w', encoding='utf-8') as f:
                json.dump(preisliste_data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"❌ Fehler beim Speichern der Preisliste: {e}")
            return False
    
    def _create_default_preisliste(self) -> dict:
        """Erstellt eine Standard-Preisliste"""
        default = {
            "success": True,
            "kategorien": [
                {"id": "kat_1", "name": "Reparatur"},
                {"id": "kat_2", "name": "Ersatzteile"},
                {"id": "kat_3", "name": "Service"}
            ],
            "artikel": [
                {"id": "art_1", "name": "Reifenwechsel", "preis": 15.0, "kategorie_id": "kat_1"},
                {"id": "art_2", "name": "Bremsbeläge", "preis": 25.0, "kategorie_id": "kat_2"},
                {"id": "art_3", "name": "Inspektion", "preis": 50.0, "kategorie_id": "kat_3"}
            ]
        }
        self.save_preisliste(default)
        return default
