import os
import secrets
import smtplib
from datetime import datetime

from dotenv import load_dotenv
from flask import Flask, render_template, request, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message

load_dotenv()

app = Flask(__name__)

# Without a SECRET_KEY in .env, use a random one that changes on every start
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY") or secrets.token_hex(32)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 465
app.config["MAIL_USE_SSL"] = True
app.config["MAIL_USERNAME"] = os.getenv("EMAIL_ADDRESS", "")
app.config["MAIL_PASSWORD"] = os.getenv("EMAIL_APP_PASSWORD", "")

db = SQLAlchemy(app)

mail = Mail(app)


class Form(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80))
    last_name = db.Column(db.String(80))
    email = db.Column(db.String(80))
    date = db.Column(db.Date)
    occupation = db.Column(db.String(80))


def send_confirmation(first_name, last_name, email, date):
    """Email the applicant a copy of their data. Return True if it was sent."""
    if not app.config["MAIL_USERNAME"] or not app.config["MAIL_PASSWORD"]:
        print("Email skipped: fill in EMAIL_ADDRESS and EMAIL_APP_PASSWORD in .env")
        return False

    message_body = f"Thank you for your submission, {first_name}. " \
                   f"Here are your data:\n{first_name}\n{last_name}\n{date}\n" \
                   f"Thank you!"
    message = Message(subject="New form submission",
                      sender=app.config["MAIL_USERNAME"],
                      recipients=[email],
                      body=message_body)
    try:
        mail.send(message)
    except (smtplib.SMTPException, OSError) as error:
        print(f"Email could not be sent: {error}")
        return False
    return True


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        date = request.form["date"]
        date_obj = datetime.strptime(date, "%Y-%m-%d").date()
        occupation = request.form["occupation"]

        form = Form(first_name=first_name, last_name=last_name,
                    email=email, date=date_obj, occupation=occupation)
        db.session.add(form)
        db.session.commit()

        if send_confirmation(first_name, last_name, email, date):
            flash(f"{first_name}, your form was submitted successfully!", "success")
        else:
            flash(f"{first_name}, your form was saved, but we could not send "
                  f"the confirmation email.", "warning")

        # Redirect so that refreshing the page does not submit the form again
        return redirect(url_for("index"))

    return render_template("index.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5001)
