from flask import Flask, Blueprint, render_template

faqs_bp = Blueprint("faqs", __name__)

@faqs_bp.route("/faqs")
def faqs():
    return render_template("faqs.html")