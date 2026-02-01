import os
from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory
from functools import wraps

app = Flask(__name__)
app.secret_key = "super-secret-key"

APK_FOLDER = "apk"

USER = {
    "email": "admin@test.com",
    "password": "1234"
}
"""
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper"""


"""@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if (
            request.form["email"] == USER["email"]
            and request.form["password"] == USER["password"]
        ):
            session["user"] = USER["email"]
            return redirect(url_for("download"))
    return render_template("login.html")"""


@app.route("/")
def download():
    apks = [f for f in os.listdir(APK_FOLDER) if f.endswith(".apk")]
    return render_template("index.html", apks=apks)


@app.route("/apk/<filename>")
def apk(filename):
    return send_from_directory(APK_FOLDER, filename, as_attachment=True)


"""@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))"""


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
