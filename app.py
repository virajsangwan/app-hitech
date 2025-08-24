from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import sqlite3

import os
app = Flask(__name__)
@app.route('/static/manifest.json')
def manifest():
    return send_from_directory(os.path.join(app.root_path, 'static'), 'manifest.json', mimetype='application/manifest+json')

@app.route('/static/service-worker.js')
def service_worker():
    return send_from_directory(os.path.join(app.root_path, 'static'), 'service-worker.js', mimetype='application/javascript')
DATABASE = 'hitech.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/installations')
def installations():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM installations')
    installations = cur.fetchall()
    conn.close()
    return render_template('installations.html', installations=installations)

@app.route('/add_installation', methods=['GET', 'POST'])
def add_installation():
    if request.method == 'POST':
        equipment = request.form['equipment']
        location = request.form['location']
        date = request.form['date']
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO installations (equipment, location, date) VALUES (?, ?, ?)', (equipment, location, date))
        conn.commit()
        conn.close()
        return redirect(url_for('installations'))
    return render_template('add_installation.html')

@app.route('/workers')
def workers():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM workers')
    workers = cur.fetchall()
    conn.close()
    return render_template('workers.html', workers=workers)

@app.route('/add_worker', methods=['GET', 'POST'])
def add_worker():
    if request.method == 'POST':
        name = request.form['name']
        role = request.form['role']
        contact = request.form['contact']
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO workers (name, role, contact) VALUES (?, ?, ?)', (name, role, contact))
        conn.commit()
        conn.close()
        return redirect(url_for('workers'))
    return render_template('add_worker.html')

@app.route('/bills')
def bills():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM bills')
    bills = cur.fetchall()
    conn.close()
    return render_template('bills.html', bills=bills)

@app.route('/add_bill', methods=['GET', 'POST'])
def add_bill():
    if request.method == 'POST':
        description = request.form['description']
        amount = request.form['amount']
        date = request.form['date']
        conn = get_db()
        cur = conn.cursor()
        cur.execute('INSERT INTO bills (description, amount, date) VALUES (?, ?, ?)', (description, amount, date))
        conn.commit()
        conn.close()
        return redirect(url_for('bills'))
    return render_template('add_bill.html')

@app.route('/ai_assistant', methods=['GET', 'POST'])
def ai_assistant():
    response = ''
    if request.method == 'POST':
        user_input = request.form['user_input']
        # Placeholder for AI integration
        response = f"AI says: {user_input} (AI integration coming soon)"
    return render_template('ai_assistant.html', response=response)

if __name__ == '__main__':
    app.run(debug=True)
