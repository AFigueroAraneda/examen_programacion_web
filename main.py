from flask import Flask, render_template, request

app = Flask(__name__)

PRICE_PER_CAN = 9000
USERS = {
    "juan": {"password": "admin", "role": "Administrador"},
    "pepe": {"password": "user", "role": "Usuario"},
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def exercise_one():
    result = None

    if request.method == "POST":
        user_name = request.form.get("name", "").strip()
        age_value = request.form.get("age", "0").strip()
        paint_cans_value = request.form.get("paint_cans", "0").strip()

        try:
            age = int(age_value)
            paint_cans = int(paint_cans_value)
        except ValueError:
            age = 0
            paint_cans = 0

        total_without_discount = paint_cans * PRICE_PER_CAN
        discount_rate = 0

        if 18 <= age <= 30:
            discount_rate = 0.15
        elif age > 30:
            discount_rate = 0.25

        discount_amount = int(total_without_discount * discount_rate)
        total_with_discount = total_without_discount - discount_amount

        result = {
            "user_name": user_name,
            "total_without_discount": total_without_discount,
            "discount_amount": discount_amount,
            "total_with_discount": total_with_discount,
        }

    return render_template("exercise_one.html", result=result)


@app.route("/ejercicio2", methods=["GET", "POST"])
def exercise_two():
    message = None

    if request.method == "POST":
        user_name = request.form.get("name", "").strip()
        password = request.form.get("password", "").strip()

        user_data = USERS.get(user_name)

        if user_data and password == user_data["password"]:
            role = user_data["role"]
            message = f"Bienvenido {role.lower()} {user_name}"
        else:
            message = "Usuario o contraseña incorrectos"

    return render_template("exercise_two.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)
