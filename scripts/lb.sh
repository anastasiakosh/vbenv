#!/bin/bash
echo ">>> Setting up Load Balancer (Nginx)..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install nginx -y

cat <<EOF > /etc/nginx/sites-available/default
upstream birdwatcher_backend {
    server 192.168.56.11:5000;
    server 192.168.56.12:5000;
}

server {
    listen 80;
    location / {
        proxy_pass http://birdwatcher_backend;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
    }
}
EOF

systemctl restart nginx
systemctl enable nginx
echo ">>> Load Balancer ia all set."