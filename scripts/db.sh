#!/bin/bash
export DEBIAN_FRONTEND=noninteractive
apt-get update -y && apt-get install mariadb-server -y

sed -i "s/bind-address.*/bind-address = 0.0.0.0/" /etc/mysql/mariadb.conf.d/50-server.cnf
systemctl restart mariadb

mysql -u root -e "CREATE DATABASE birdwatcher;"
mysql -u root -e "GRANT ALL PRIVILEGES ON birdwatcher.* TO 'bird_user'@'%' IDENTIFIED BY '12345';"
mysql -u root -e "FLUSH PRIVILEGES;"

mysql -u bird_user -p12345 birdwatcher -e "
CREATE TABLE posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    description TEXT,
    location VARCHAR(100),
    image_file VARCHAR(100)
);
INSERT INTO posts (title, description, location, image_file) VALUES
('Eurasian Eagle-Owl', 'Massive eagle-owl with glowing orange eyes. Hunts quietly at night.', 'Carpathian Mountains', 'owl.jpg'),
('Golden Eagle', 'A huge bird of prey. Extremely fast and dangerous.', 'Alps Region', 'eagle.jpg');
"