from flask import Blueprint, render_template, request, flash, redirect, url_for, session

support_bp = Blueprint("support", __name__)

@support_bp.route("/support", methods=["GET", "POST"])
def support():
    if request.method == "POST":
        # Process the form data
        pass
    return render_template("support.html")