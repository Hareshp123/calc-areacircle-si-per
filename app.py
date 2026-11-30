from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    calculation = ""

    if request.method == "POST":
        calculation = request.form.get("calculation")

        try:
            if calculation == "circle":
                r = float(request.form["radius"])

                if r < 0:
                    error = "Radius cannot be negative."
                else:
                    area = 3.14 * r * r
                    result = f"Area of Circle = {area:.2f}"

            elif calculation == "percentage":
                n = float(request.form["obtain"])
                total = float(request.form["total"])

                if total == 0:
                    error = "Total value cannot be zero."
                else:
                    per = (n / total) * 100
                    result = f"Percentage = {per:.2f}%"

            elif calculation == "interest":
                p = float(request.form["price"])
                r = float(request.form["rate"])
                n = float(request.form["time"])

                si = p * r * n / 100
                result = f"Simple Interest = {si:.2f}"

        except ValueError:
            error = "Please enter valid numbers."

    return render_template(
        "index.html",
        result=result,
        error=error,
        calculation=calculation
    )

if __name__ == "__main__":
    app.run(debug=True)