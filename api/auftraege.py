"""
Aufträge API
Endpunkte für Auftrags-Management
"""
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import json
import os
import sys

# Storage importieren
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from storage.json_store import JsonStorage

auftraege_bp = Blueprint('auftraege', __name__)
storage = JsonStorage()

@auftraege_bp.route('/upload/auftrag', methods=['POST'])
def upload_auftrag():
    """
    Empfängt einen Auftrag von der App
    Format: Multipart (JSON + Fotos)
    """
    try:
        # 1. JSON-Daten extrahieren
        auftrag_json = request.form.get('auftrag')
        if not auftrag_json:
            return jsonify({
                'success': False,
                'error': 'Keine Auftragsdaten gefunden'
            }), 400
        
        auftrag_data = json.loads(auftrag_json)
        auftragsnummer = auftrag_data.get('auftragsnummer')
        
        if not auftragsnummer:
            return jsonify({
                'success': False,
                'error': 'Auftragsnummer fehlt'
            }), 400
        
        # 2. Auftrag speichern
        if not storage.save_auftrag(auftrag_data):
            return jsonify({
                'success': False,
                'error': 'Fehler beim Speichern'
            }), 500
        
        # 3. Fotos speichern
        photo_count = 0
        for key in request.files:
            if key.startswith('photo_'):
                file = request.files[key]
                filename = secure_filename(file.filename)
                
                # Foto-Daten lesen und speichern
                photo_data = file.read()
                storage.save_photo(auftragsnummer, photo_data, filename)
                photo_count += 1
        
        print(f"✅ Auftrag #{auftragsnummer} empfangen ({photo_count} Fotos)")
        
        return jsonify({
            'success': True,
            'message': f'Auftrag #{auftragsnummer} gespeichert',
            'photo_count': photo_count
        }), 200
        
    except Exception as e:
        print(f"❌ Upload-Fehler: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@auftraege_bp.route('/sync-status/<auftragsnummer>', methods=['GET'])
def sync_status(auftragsnummer):
    """
    Gibt den aktuellen Status eines Auftrags zurück
    """
    try:
        auftrag = storage.load_auftrag(auftragsnummer)
        
        if not auftrag:
            return jsonify({
                'success': False,
                'error': 'Auftrag nicht gefunden'
            }), 404
        
        return jsonify({
            'success': True,
            'auftragsnummer': auftragsnummer,
            'status': auftrag.get('status', 'NICHT_BEGONNEN'),
            'timestamp': auftrag.get('scanDate', '')
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@auftraege_bp.route('/api/auftraege', methods=['GET'])
def get_auftraege():
    """
    Liste alle Aufträge (für Dashboard)
    """
    try:
        auftraege = storage.list_auftraege()
        return jsonify({
            'success': True,
            'auftraege': auftraege
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@auftraege_bp.route('/api/auftraege/<auftragsnummer>', methods=['GET'])
def get_auftrag_detail(auftragsnummer):
    """
    Gibt vollständige Details eines Auftrags zurück
    """
    try:
        auftrag = storage.load_auftrag(auftragsnummer)
        
        if not auftrag:
            return jsonify({
                'success': False,
                'error': 'Auftrag nicht gefunden'
            }), 404
        
        return jsonify({
            'success': True,
            'auftrag': auftrag
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@auftraege_bp.route('/api/auftraege/<auftragsnummer>/status', methods=['PUT'])
def update_auftrag_status(auftragsnummer):
    """
    Ändert den Status eines Auftrags
    """
    try:
        data = request.get_json()
        new_status = data.get('status')
        
        if new_status not in ['NICHT_BEGONNEN', 'IN_BEARBEITUNG', 'FERTIG']:
            return jsonify({
                'success': False,
                'error': 'Ungültiger Status'
            }), 400
        
        if storage.update_status(auftragsnummer, new_status):
            print(f"📝 Auftrag #{auftragsnummer} → {new_status}")
            return jsonify({
                'success': True,
                'message': f'Status geändert zu {new_status}'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Fehler beim Update'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
