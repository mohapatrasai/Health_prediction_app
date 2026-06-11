from flask import Flask, render_template, request, redirect
import sqlite3
import pickle
from datetime import datetime

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

# Create DB
def init_db():
    conn = sqlite3.connect("database.db")
    conn.execute('''CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        dob TEXT,
        email TEXT,
        glucose REAL,
        hemoglobin REAL,
        cholesterol REAL,
        remarks TEXT
    )''')
    conn.close()

init_db()

# Home
@app.route('/')
def index():
    conn = sqlite3.connect("database.db")
    data = conn.execute("SELECT * FROM patients").fetchall()
    conn.close()
    return render_template("index.html", data=data)

# Add
@app.route('/add', methods=['GET','POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        dob = request.form['dob']
        email = request.form['email']
        glucose = float(request.form['glucose'])
        hemoglobin = float(request.form['hemoglobin'])
        cholesterol = float(request.form['cholesterol'])

        if datetime.strptime(dob, "%Y-%m-%d") > datetime.now():
            return "Invalid DOB"

        prediction = model.predict([[glucose, hemoglobin, cholesterol]])[0]

        conn = sqlite3.connect("database.db")
        conn.execute("INSERT INTO patients (name,dob,email,glucose,hemoglobin,cholesterol,remarks) VALUES (?,?,?,?,?,?,?)",
                     (name,dob,email,glucose,hemoglobin,cholesterol,prediction))
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template("add.html")

# Delete
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect("database.db")
    conn.execute("DELETE FROM patients WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = sqlite3.connect("database.db")

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        conn.execute("UPDATE patients SET name=?, email=? WHERE id=?", (name, email, id))
        conn.commit()
        conn.close()
        return redirect('/')

    data = conn.execute("SELECT * FROM patients WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("edit.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)