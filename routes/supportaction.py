from flask import Flask, Blueprint, render_template

supportaction_bp = Blueprint("supportaction", __name__)

@supportaction_bp.route("/supportaction")
def supportaction():
    return render_template("support-action.html")