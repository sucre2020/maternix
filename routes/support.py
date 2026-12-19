from flask import Blueprint, render_template, request, redirect, flash, url_for
from datetime import datetime, timezone
from db.database import inquiries_collection
from email_validator import validate_email, EmailNotValidError
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import re


support_bp = Blueprint("support", __name__)


# Rate limiter
# This limits requests based on the user's IP address.
limiter = Limiter(
    key_func=get_remote_address
)


# Validation patterns

NAME_PATTERN = re.compile(
    r"^[A-Za-zÀ-ÖØ-öø-ÿ' -]+$"
)

PHONE_PATTERN = re.compile(
    r"^0\d{10}$"
)


def clean_text(value, max_length):
    """
    Remove leading/trailing whitespace and reject
    empty or excessively long values.
    """

    if not isinstance(value, str):
        return None

    value = value.strip()

    if not value:
        return None

    if len(value) > max_length:
        return None

    return value


@support_bp.route("/support", methods=["GET", "POST"])
@limiter.limit("5 per minute", methods=["POST"])
def support():

    # --------------------------------------------------
    # Display support page
    # --------------------------------------------------

    if request.method == "GET":
        return render_template("support.html")


    # --------------------------------------------------
    # Get submitted form data
    # --------------------------------------------------

    first_name = clean_text(
        request.form.get("firstName", ""),
        50
    )

    last_name = clean_text(
        request.form.get("lastName", ""),
        50
    )

    email = clean_text(
        request.form.get("email", ""),
        254
    )

    phone = clean_text(
        request.form.get("phone", ""),
        11
    )

    subject = clean_text(
        request.form.get("subject", ""),
        150
    )

    message = clean_text(
        request.form.get("message", ""),
        5000
    )

    consultationDate = clean_text(
        request.form.get("consultationDate", ""),
        10
    )

    consultationTime = clean_text(
        request.form.get("consultationTime", ""),
        10
    )

    consultationNotes = clean_text(
        request.form.get("consultationNotes", ""),
        2000
    )

    # --------------------------------------------------
    # Required field validation
    # --------------------------------------------------

    if not all([
        first_name,
        last_name,
        email,
        phone,
        subject,
        message
    ]):

        flash(
            "All fields are required.",
            "error"
        )

        return redirect(
            url_for("support.support")
        )


    # --------------------------------------------------
    # First name validation
    # --------------------------------------------------

    if not NAME_PATTERN.fullmatch(first_name):

        flash(
            "Please enter a valid first name.",
            "error"
        )

        return redirect(
            url_for("support.support")
        )


    # --------------------------------------------------
    # Last name validation
    # --------------------------------------------------

    if not NAME_PATTERN.fullmatch(last_name):

        flash(
            "Please enter a valid last name.",
            "error"
        )

        return redirect(
            url_for("support.support")
        )


    # --------------------------------------------------
    # Nigerian phone number validation
    # --------------------------------------------------
    #
    # Expected format:
    #
    # 08012345678
    # 08123456789
    # 09012345678
    #
    # Exactly 11 digits beginning with 0.
    # --------------------------------------------------

    if not PHONE_PATTERN.fullmatch(phone):

        flash(
            "Please enter a valid Nigerian phone number.",
            "error"
        )

        return redirect(
            url_for("support.support")
        )


    # --------------------------------------------------
    # Email validation
    # --------------------------------------------------

    try:

        validated_email = validate_email(
            email,
            check_deliverability=False
        )

        email = validated_email.normalized

    except EmailNotValidError:

        flash(
            "Please enter a valid email address.",
            "error"
        )

        return redirect(
            url_for("support.support")
        )


    # --------------------------------------------------
    # Create controlled database document
    # --------------------------------------------------

    inquiry = {
        "firstName": first_name,
        "lastName": last_name,
        "email": email,
        "phone": phone,
        "subject": subject,
        "message": message,
        "timestamp": datetime.now(timezone.utc),
        "consultationDate": consultationDate,
        "consultationTime": consultationTime,
        "consultationNotes": consultationNotes
    }


    # --------------------------------------------------
    # Save inquiry to MongoDB
    # --------------------------------------------------

    try:

        inquiries_collection.insert_one(inquiry)

    except Exception:

        flash(
            "We could not submit your inquiry right now. "
            "Please try again later.",
            "error"
        )

        return redirect(
            url_for("support.support")
        )


    # --------------------------------------------------
    # Successful submission
    # --------------------------------------------------

    # flash(
    #     "Your message has been sent successfully.",
    #     "success"
    # )

    return render_template(
        "supportmgs_submit_success.html",
        first_name=first_name,
        last_name=last_name,
        email=email,
        phone=phone,
        subject=subject,
        message=message
    )

    # return redirect(
    #     url_for("support.support")
    # )