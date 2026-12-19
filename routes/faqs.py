from flask import Blueprint, render_template

faqs_bp = Blueprint("faqs", __name__)

@faqs_bp.route("/faqs")
def faqs():
    return render_template("faqs.html")