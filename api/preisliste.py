"""
Preisliste API
Endpunkte für Artikel- und Kategorie-Verwaltung
"""
from flask import Blueprint, request, jsonify
import os
import sys

# Storage importieren
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from storage.json_store import JsonStorage

preisliste_bp = Blueprint('preisliste', __name__)
storage = JsonStorage()

@preisliste_bp.route('/preisliste', methods=['GET'])
def get_preisliste():
    """
    Gibt die komplette Preisliste zurück
    """
    try:
        preisliste = storage.load_preisliste()
        return jsonify(preisliste), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@preisliste_bp.route('/api/preisliste', methods=['PUT'])
def update_preisliste():
    """
    Aktualisiert die Preisliste (für Dashboard)
    """
    try:
        data = request.get_json()
        
        if storage.save_preisliste(data):
            print("✅ Preisliste aktualisiert")
            return jsonify({
                'success': True,
                'message': 'Preisliste gespeichert'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Fehler beim Speichern'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@preisliste_bp.route('/api/preisliste/artikel', methods=['POST'])
def add_artikel():
    """
    Fügt einen neuen Artikel hinzu
    """
    try:
        data = request.get_json()
        preisliste = storage.load_preisliste()
        
        # Neuen Artikel erstellen
        new_artikel = {
            'id': f"art_{len(preisliste['artikel']) + 1}",
            'name': data.get('name'),
            'preis': float(data.get('preis', 0)),
            'kategorie_id': data.get('kategorie_id')
        }
        
        preisliste['artikel'].append(new_artikel)
        
        if storage.save_preisliste(preisliste):
            print(f"✅ Artikel hinzugefügt: {new_artikel['name']}")
            return jsonify({
                'success': True,
                'artikel': new_artikel
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Fehler beim Speichern'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@preisliste_bp.route('/api/preisliste/kategorie', methods=['POST'])
def add_kategorie():
    """
    Fügt eine neue Kategorie hinzu
    """
    try:
        data = request.get_json()
        preisliste = storage.load_preisliste()
        
        # Neue Kategorie erstellen
        new_kategorie = {
            'id': f"kat_{len(preisliste['kategorien']) + 1}",
            'name': data.get('name')
        }
        
        preisliste['kategorien'].append(new_kategorie)
        
        if storage.save_preisliste(preisliste):
            print(f"✅ Kategorie hinzugefügt: {new_kategorie['name']}")
            return jsonify({
                'success': True,
                'kategorie': new_kategorie
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Fehler beim Speichern'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
