from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/api/birds')
def get_birds():
    backend_ip = os.popen('hostname -I').read().strip()
    
    birds_payload = [
        {"name": "Eurasian Eagle-Owl", "icon": "🦉", "location": "Carpathian Mountains", "status": "Active Protected"},
        {"name": "Golden Eagle", "icon": "🦅", "location": "Alps Region", "status": "Resting/Monitored"},
        {"name": "Peregrine Falcon", "icon": "⚡", "location": "Kyiv Urban Area", "status": "Hunting"}
    ]
    
    return jsonify({
        "backend_ip": backend_ip,
        "birds": birds_payload
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)