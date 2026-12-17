import sqlite3

from flask import Flask, redirect, render_template, request


DATABASE = "example.db"


def connect_db():
    connection = sqlite3.connect(DATABASE)
    connection.execute(
        """CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            info TEXT NOT NULL
        )"""
    )
    return connection


def add_product(name, price, info):
    connection = connect_db()
    connection.execute(
        "INSERT INTO products (name, price, info) VALUES (?, ?, ?)",
        (name, price, info),
    )
    connection.commit()
    connection.close()


app = Flask(__name__)


@app.route("/")
def homepage():
    return render_template("homepage.html")


@app.route("/about")
def about():
    datas = ["Timur", "Nurik", "Aydos"]
    return render_template("about.html", datas=datas)


@app.route("/add_product", methods=["GET", "POST"])
@app.route("/add_person", methods=["GET", "POST"])
def add_pr():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price = request.form.get("price", "")
        info = request.form.get("info", "").strip()

        if name and price and info:
            add_product(name, float(price), info)

        return redirect("/")

    return render_template("add.html")


if __name__ == "__main__":
    app.run(debug=True)