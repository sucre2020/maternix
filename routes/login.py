import bcrypt
from datetime import datetime, timedelta

from flask import(
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from db.database import users_collection

login_bp = Blueprint("login", __name__)

@login_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")
    
    username = request.form.get("username")
    password = request.form.get("password")

    if not username or not password:
        flash("Please enter both username and password.", "warning")
        return render_template("login.html")
    


        # Find the mother in the database by username
        #mother = mothers_collection.find_one({"username": username})

    user = users_collection.find_one({"username": username})

    if not user:
        flash("Invalid username or password.", "danger")
        return render_template("login.html")
    
    # verify the password

    if not bcrypt.checkpw(password.encode("utf-8"), user["password_hash"]):
        flash("Invalid username or password.", "danger")
        return render_template("login.html")

    # update last login time

    users_collection.update_one(
        {"_id": user["_id"]},
        {"$set": {"last_login": datetime.utcnow()}}
    )

    # set session variables
    session["user_id"] = str(user["_id"])
    session["username"] = user["username"]
    session["email"] = user.get("email")
    session["first_name"] = user["first_name"]
    session["last_name"] = user["last_name"]
    session["logged_in"] = True

    flash(f"Login successful!, {user['first_name']}", "success")


    #redirect 

    return redirect(url_for("index.index"))