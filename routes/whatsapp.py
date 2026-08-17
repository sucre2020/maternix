from flask import Blueprint, redirect
from urllib.parse import quote
import os

WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER")

whatsapp_bp = Blueprint("whatsapp", __name__)

@whatsapp_bp.route("/whatsapp")
def whatsapp():
    message = quote("Hello Maternix")
    return redirect(
        f"https://wa.me/{WHATSAPP_NUMBER}?text={message}"
    )