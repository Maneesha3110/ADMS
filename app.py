from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# ----------------------------
# MySQL Connection using UNIX socket
# ----------------------------
conn = mysql.connector.connect(
    user='root',                       # your MySQL username
    password='Chitti123',              # your MySQL password
    unix_socket='/var/run/mysqld/mysqld.sock',  # UNIX socket path
    database='petsdb'                  # your database name
)

cursor = conn.cursor(dictionary=True)  # use dictionary=True to access rows by column name

# ----------------------------
# READ - Show All Pets
# ----------------------------
@app.route("/")
def index():
    cursor.execute("SELECT * FROM pets")
    pets = cursor.fetchall()
    return render_template("index.html", pets=pets)

# ----------------------------
# CREATE - Add Pet Form Page
# ----------------------------
@app.route("/add")
def add_pet_page():
    return render_template("add_pet.html")

# ----------------------------
# CREATE - Add Pet Data
# ----------------------------
@app.route("/add_pet", methods=["POST"])
def add_pet():
    name = request.form["name"]
    type_pet = request.form["type"]
    food = request.form["food"]
    age = request.form["age"]
    weight = request.form["weight"]

    sql = "INSERT INTO pets (name, type, food, age, weight) VALUES (%s, %s, %s, %s, %s)"
    values = (name, type_pet, food, age, weight)

    cursor.execute(sql, values)
    conn.commit()  # <- use conn, not db

    return redirect("/")

# ----------------------------
# DELETE - Remove a Pet
# ----------------------------
@app.route("/delete/<int:id>")
def delete_pet(id):
    cursor.execute("DELETE FROM pets WHERE id=%s", (id,))
    conn.commit()
    return redirect("/")

# ----------------------------
# UPDATE PAGE - Show Form to Update
# ----------------------------
@app.route("/update/<int:id>")
def update_page(id):
    cursor.execute("SELECT * FROM pets WHERE id=%s", (id,))
    pet = cursor.fetchone()
    return render_template("update_pet.html", pet=pet)

# ----------------------------
# UPDATE DATA - Submit Updated Pet
# ----------------------------
@app.route("/update_pet/<int:id>", methods=["POST"])
def update_pet(id):
    name = request.form["name"]
    type_pet = request.form["type"]
    food = request.form["food"]
    age = request.form["age"]
    weight = request.form["weight"]

    sql = """UPDATE pets
             SET name=%s, type=%s, food=%s, age=%s, weight=%s
             WHERE id=%s"""
    values = (name, type_pet, food, age, weight, id)

    cursor.execute(sql, values)
    conn.commit()
    return redirect("/")

# ----------------------------
# Run the Flask App
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)
