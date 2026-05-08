from flask import Flask, render_template, request, redirect, session, url_for
import json
import os

app = Flask(__name__)
app.secret_key = "secret123"

DATA_FILE = "data/products.json"

# ================= INIT =================
if not os.path.exists("data"):
    os.makedirs("data")

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

# ================= LOAD / SAVE =================
def load_products():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_products(products):
    with open(DATA_FILE, "w") as f:
        json.dump(products, f, indent=4)

# ================= HOME =================
@app.route("/")
def home():
    products = load_products()
    return render_template("index.html", products=products)

# ================= LOGIN =================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "1234":
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))

        return render_template("login.html", error="Identifiants incorrects")

    return render_template("login.html")

# ================= ADMIN CHECK =================
def admin_required():
    return session.get("admin") == True

# ================= DASHBOARD =================
@app.route("/admin/dashboard")
def admin_dashboard():

    if not session.get("admin"):
        return redirect("/login")

    products = load_products()

    stats = {
        "products": len(products),
        "orders": 320,
        "clients": 1240,
        "revenue": 12450
    }

    return render_template("admin/dashboard.html", stats=stats)

# ================= PRODUCTS PAGE =================
@app.route("/admin/products")
def products_page():

    if not session.get("admin"):
        return redirect("/login")

    products = load_products()
    return render_template("admin/products.html", products=products)

# ================= ADD PRODUCT =================
@app.route("/admin/add", methods=["POST"])
def add_product():

    if not admin_required():
        return redirect(url_for("login"))

    products = load_products()

    new_product = {
        "name": request.form.get("name"),
        "price": request.form.get("price"),
        "category": request.form.get("category")
    }

    products.append(new_product)
    save_products(products)

    return redirect(url_for("products_page"))

# ================= DELETE PRODUCT =================
@app.route("/admin/delete/<int:index>")
def delete_product(index):

    if not admin_required():
        return redirect(url_for("login"))

    products = load_products()

    if 0 <= index < len(products):
        products.pop(index)
        save_products(products)

    return redirect(url_for("products_page"))

# ================= LOGOUT =================
@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)