from flask import Flask, render_template, request
import sqlite3
import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS diary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT,
            time TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    if request.method == 'POST':
        content = request.form['content']
        time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        c.execute("INSERT INTO diary (content, time) VALUES (?, ?)", (content, time))
        conn.commit()

    c.execute("SELECT * FROM diary ORDER BY id DESC")
    data = c.fetchall()
    conn.close()

    return render_template('index.html', data=data)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)