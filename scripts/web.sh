#!/bin/bash
echo ">>> Setting up Web Сервера..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install python3 python3-pip python3-venv -y

APP_DIR="/opt/birdwatcher"
cd $APP_DIR
python3 -m venv venv
./venv/bin/pip install -r requirements.txt

cat <<EOF > /etc/systemd/system/birdwatcher.service
[Unit]
Description=Gunicorn instance to serve Birdwatcher App
After=network.target

[Service]
User=root
WorkingDirectory=$APP_DIR
Environment="PATH=$APP_DIR/venv/bin"
ExecStart=$APP_DIR/venv/bin/gunicorn --workers 2 --bind 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl start birdwatcher
systemctl enable birdwatcher
echo ">>> Web Сервер is ready and all set on port 5000."