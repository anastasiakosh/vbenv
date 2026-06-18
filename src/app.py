from flask import Flask, render_template, request, redirect, url_for
import pymysql
import os

app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host='192.168.56.13',
        user='bird_user',
        password='12345',
        database='birdwatcher',
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    server_ip = os.popen('hostname -I').read().strip()
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts ORDER BY id DESC")
    posts = cursor.fetchall()
    conn.close()
    
    return render_template('index.html', posts=posts, server_ip=server_ip)

@app.route('/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        location = request.form['location']
        image_file = 'eagle.jpg' 
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO posts (title, description, location, image_file) VALUES (%s, %s, %s, %s)",
            (title, description, location, image_file)
        )
        conn.commit()
        conn.close()
        
        return redirect(url_for('index'))
        
    return render_template('add.html')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)