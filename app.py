from flask import Flask, render_template, request
from email_generator import generate_email

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    generated_email = ""

    if request.method == "POST":

        name = request.form.get("name")
        purpose = request.form.get("purpose")
        tone = request.form.get("tone")
        details = request.form.get("details")

        generated_email = generate_email(
            name,
            purpose,
            tone,
            details
        )

    return render_template(
        "index.html",
        generated_email=generated_email
    )


if __name__ == "__main__":
    app.run(debug=True)