from flask import Flask, request, render_template, jsonify, redirect, session
from db import conn

app = Flask(__name__)
app.secret_key = "secret123"   # 🔐 required

# 🔴 Home (protected)
@app.route('/')
def home():
    if 'user' not in session:
        return redirect('/login')
    return render_template("index.html")

# 🔴 Signup
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        cur = conn.cursor()
        cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()

        return redirect('/login')

    return render_template("signup.html")

# 🔴 Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cur.fetchone()

        if user:
            session['user'] = username
            return redirect('/')
        else:
            return "Invalid login"

    return render_template("login.html")

# 🔴 Logout
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

# 🔴 Sensor API (same)
@app.route('/data', methods=['POST'])
def receive():
    temp = request.json['temperature']

    cur = conn.cursor()
    cur.execute("INSERT INTO temp (value) VALUES (%s)", (temp,))
    conn.commit()

    print("Saved:", temp)
    return "OK"

# 🔴 Graph data (protected optional)
@app.route('/get-data')
def get_data():
    if 'user' not in session:
        return jsonify([])

    cur = conn.cursor()
    cur.execute("SELECT value FROM temp ORDER BY id DESC LIMIT 10")
    rows = cur.fetchall()

    values = [r[0] for r in rows]
    return jsonify(values[::-1])

# 🔥 IMPORTANT
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
