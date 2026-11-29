from flask import Blueprint, render_template, request, flash, redirect, url_for, session

blog_bp = Blueprint("blog", __name__)

@blog_bp.route("/blog")
def blog():
    return render_template("blog.html")