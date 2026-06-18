#!/bin/bash
echo ">>> Setting up Database Server..."
export DEBIAN_FRONTEND=noninteractive
apt-get update -y

ufw --force enable
ufw allow ssh

ufw allow from 192.168.56.11 to any port 5432
ufw allow from 192.168.56.12 to any port 5432

echo ">>> Database Server protected by a firewall."