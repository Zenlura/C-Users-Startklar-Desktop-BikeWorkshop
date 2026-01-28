"""
Status API
Endpunkte für Server-Status und Ping
"""
from flask import Blueprint, jsonify
from datetime import datetime

status_bp = Blueprint('status', __name__)

@status_bp.route('/ping', methods=['GET'])
def ping():
    """
    Einfacher Ping-Test
    """
    return jsonify({
        'success': True,
        'message': 'pong',
        'timestamp': datetime.now().isoformat()
    }), 200


@status_bp.route('/status', methods=['GET'])
def status():
    """
    Server-Status
    """
    return jsonify({
        'success': True,
        'server': 'Bike Workshop Server',
        'version': '1.0',
        'status': 'running',
        'timestamp': datetime.now().isoformat()
    }), 200
