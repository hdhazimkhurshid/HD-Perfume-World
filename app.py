from flask import Flask, render_template, redirect, url_for, request, session
import sqlite3
from db import get_db_connection

app = Flask(__name__)
app.secret_key = "hd_perfume_world_2026"

products = [
    {
        "name": "Oud Royal",
        "price": "₹999",
        "image": "https://images.unsplash.com/photo-1541643600914-78b084683601?w=500"
    },
    {
        "name": "Blue Ocean",
        "price": "₹799",
        "image": "https://images.unsplash.com/photo-1594035910387-fea47794261f?w=500"
    },
    {
        "name": "Luxury Musk",
        "price": "₹1199",
        "image": "https://images.unsplash.com/photo-1523293182086-7651a899d37f?w=500"
    }
]

cart = []

wishlist = []

@app.route("/")
def home():

    search = request.args.get("search", "")

    conn = get_db_connection()

    if search:
        products = conn.execute(
            "SELECT * FROM products WHERE name LIKE ?",
            ('%' + search + '%',)
        ).fetchall()
    else:
        products = conn.execute(
            "SELECT * FROM products"
        ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        products=products,
        cart_count=len(cart),
        search=search
    )

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "12345":
            session["admin"] = True
            return redirect(url_for("admin"))
        else:
            return "Invalid Username or Password"

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("login"))

@app.route("/checkout")
def checkout():

    cart.clear()

    return render_template("checkout.html")

@app.route("/product/<int:id>")
def product_details(id):

    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template("product.html", product=product)

@app.route("/admin")
def admin():

    if "admin" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    products = conn.execute("SELECT * FROM products").fetchall()

    conn.close()

    return render_template("admin.html", products=products)

@app.route("/add-product", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        name = request.form["name"]
        price = request.form["price"]
        image = request.form["image"]

        conn = get_db_connection()

        conn.execute(
            "INSERT INTO products (name, price, image) VALUES (?, ?, ?)",
            (name, price, image)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("admin"))

    return render_template("add_product.html")

@app.route("/add/<int:id>")
def add(id):
    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (id,)
    ).fetchone()

    conn.close()

    if product:
        cart.append(product)

    return redirect(url_for("cart_page"))

@app.route("/cart")
def cart_page():
    total = 0

    for item in cart:
        price = item["price"]
        total += price

    return render_template("cart.html", cart=cart, total=total)

@app.route("/remove/<int:id>")
def remove(id):
    if id < len(cart):
        cart.pop(id)
    return redirect(url_for("cart_page"))

@app.route("/wishlist")
def wishlist_page():
    return render_template("wishlist.html", wishlist=wishlist)

@app.route("/place-order")
def place_order():

    cart.clear()

    return render_template("order_success.html")

@app.route("/wishlist-add/<int:id>")
def wishlist_add(id):

    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    if product:
        wishlist.append(product)

    return redirect(url_for("wishlist_page"))

@app.route("/delete-product/<int:id>")
def delete_product(id):

    conn = get_db_connection()

    conn.execute("DELETE FROM products WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return redirect(url_for("admin"))

@app.route("/edit-product/<int:id>", methods=["GET", "POST"])
def edit_product(id):

    conn = get_db_connection()

    if request.method == "POST":

        name = request.form["name"]
        price = request.form["price"]
        image = request.form["image"]

        conn.execute(
            "UPDATE products SET name=?, price=?, image=? WHERE id=?",
            (name, price, image, id)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("admin"))

    product = conn.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template("edit_product.html", product=product)

if __name__ == "__main__":
    app.run(debug=True)