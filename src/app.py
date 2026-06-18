from flask import Flask, render_template_string
import os

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Birdwatcher</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            color: white;
        }
        .bento-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 24px;
            width: 90%;
            max-width: 1200px;
            padding: 40px 0;
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 24px;
            padding: 32px;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease;
        }
        .glass-card:hover {
            transform: translateY(-5px);
        }
        .header-card {
            grid-column: 1 / -1;
            text-align: center;
        }
        h1 { margin: 0 0 10px 0; font-size: 2.5em; font-weight: 600; }
        h2 { margin: 0 0 15px 0; font-size: 1.5em; font-weight: 500; }
        p { margin: 0; opacity: 0.8; line-height: 1.6; }
        .server-info {
            display: inline-block;
            margin-top: 15px;
            padding: 8px 16px;
            background: rgba(0, 0, 0, 0.2);
            border-radius: 12px;
            font-family: monospace;
        }
    </style>
</head>
<body>
    <div class="bento-container">
        <div class="glass-card header-card">
            <h1>Birdwatcher Dashboard</h1>
            <p>Modern wildlife tracking system.</p>
            <div class="server-info">Served by: {{ server_ip }}</div>
        </div>
        
        <div class="glass-card">
            <h2>Eurasian Eagle-Owl</h2>
            <p>Location: Carpathian Mountains</p>
            <p>Status: Active</p>
        </div>

        <div class="glass-card">
            <h2>Golden Eagle</h2>
            <p>Location: Alps</p>
            <p>Status: Resting</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    server_ip = os.popen('hostname -I').read().strip()
    return render_template_string(HTML_TEMPLATE, server_ip=server_ip)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)