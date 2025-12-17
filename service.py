from flask import Flask, jsonify, send_from_directory
import threading
import os
from main import run_pipeline
from configs.settings import settings

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "hubspot_deals_etl"}), 200

@app.route('/run', methods=['POST'])
def trigger_pipeline():
    """
    Trigger the ETL pipeline asynchronously.
    """
    thread = threading.Thread(target=run_pipeline)
    thread.start()
    return jsonify({"status": "started", "message": "Pipeline execution triggered"}), 202

@app.route('/docs', methods=['GET'])
def get_docs():
    """
    Serve the documentation.
    """
    return jsonify({
        "endpoints": {
            "/health": "GET - Check service health",
            "/run": "POST - Trigger the ETL pipeline manually",
            "/docs": "GET - This documentation"
        },
        "description": "HubSpot Deals ETL Service using DLT"
    })

if __name__ == '__main__':
    port = 5200
    if settings.ENV == 'stage':
        port = 5201
    elif settings.ENV == 'prod':
        port = 5202
        
    app.run(host='0.0.0.0', port=port)
