from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", success=False)

@app.route("/Save", methods=["POST"])
def save():
    name = request.form.get("t1")
    email = request.form.get("t2")
    phone = request.form.get("t3")
    message = request.form.get("t4")
    address = request.form.get("t5")

    con = sqlite3.connect("contact.db")
    cur = con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS message(name TEXT, email TEXT, phone TEXT, msg TEXT, address TEXT)")
    cur.execute("INSERT INTO message VALUES (?,?,?,?,?)", (name, email, phone, message, address))
    con.commit()
    con.close()

    return render_template("index.html", success=True)

if __name__ == "__main__":
    app.run(debug=True)
