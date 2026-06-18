from flask import Flask, render_template_string
import os

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Birdwatcher UI</title>
    <style>
        body {
            margin: 0; padding: 0;
            font-family: -apple-system, sans-serif;
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            min-height: 100vh;
            display: flex; justify-content: center; align-items: center;
            color: white;
        }
        .bento-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 24px; width: 90%; max-width: 1200px; padding: 40px 0;
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 24px; padding: 32px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            transition: transform 0.3s ease;
        }
        .glass-card:hover { transform: translateY(-5px); }
        .header-card { grid-column: 1 / -1; text-align: center; }
        .server-info { font-family: monospace; opacity: 0.6; margin-top: 10px; }
    </style>
</head>
<body>
    <div class="bento-container" id="bento-grid">
        <div class="glass-card header-card">
            <h1>Birdwatcher Dashboard</h1>
            <p>Microservices Architecture Model</p>
            <div class="server-info">UI Node IP: {{ server_ip }}</div>
        </div>
    </div>

    <script>
        fetch('/api/birds')
            .then(response => response.json())
            .then(data => {
                const grid = document.getElementById('bento-grid');
                data.birds.forEach(bird => {
                    const card = document.createElement('div');
                    card.className = 'glass-card';
                    card.innerHTML = `
                        <h2>${bird.icon} ${bird.name}</h2>
                        <p><strong>Region:</strong> ${bird.location}</p>
                        <p><strong>Status:</strong> ${bird.status}</p>
                        <div class="server-info" style="font-size:0.8em;">API Response Source: ${data.backend_ip}</div>
                    `;
                    grid.appendChild(card);
                });
            })
            .catch(err => console.error("API Fetch Error:", err));
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    server_ip = os.popen('hostname -I').read().strip()
    return render_template_string(HTML_TEMPLATE, server_ip=server_ip)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)