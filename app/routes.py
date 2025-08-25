from flask import Blueprint, render_template, jsonify
import datetime
import os
import socket

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    container_info = {
        'hostname': socket.gethostname(),
        'platform': os.name,
        'release': os.uname().release if hasattr(os, 'uname') else 'N/A'
    }
    return render_template('index.html', container_info=container_info)

@main_bp.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.datetime.utcnow().isoformat(),
        'container_id': socket.gethostname()
    })

@main_bp.route('/info')
def container_info():
    return jsonify({
        'hostname': socket.gethostname(),
        'platform': os.name,
        'release': os.uname().release if hasattr(os, 'uname') else 'N/A',
        'python_version': os.environ.get('PYTHON_VERSION', 'Unknown')
    })