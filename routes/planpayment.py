from flask import (
    Blueprint,
    session,
    redirect,
    url_for,
    flash,
    request,
    render_template,
)
import os
import uuid
from datetime import datetime

import requests

PAYSTACK_SECRET_KEY = os.getenv("PAYSTACK_SECRET_KEY")

# Import MongoDB collection

from db.database import plans_collection

planpayment_bp = Blueprint("planpayment", __name__)


# ---------------------------------
# Initialize Payment
# ---------------------------------
@planpayment_bp.route("/plan/payment")
def initialize_payment():

    plan = session.get("plan")

    if not plan:
        flash("No plan selected.", "danger")
        return redirect(url_for("plans.plans"))

    headers = {
        "Authorization": f"Bearer {PAYSTACK_SECRET_KEY}",
        "Content-Type": "application/json",
    }

    # Retrieve both IDs
    user_id = session.get("user_id")  # From login session
    plan = session.get("plan")

    payload = {
        "email": plan["email"],
        "amount": plan["total_price"] * 100,  # Paystack expects Kobo
        "callback_url": url_for(
            "planpayment.verify_payment",
            _external=True,
        ),
        "metadata": {
            "firstName": plan["firstName"],
            "lastName": plan["lastName"],
            "plan_id": plan["plan_id"],  # Tracks WHAT they bought
            "user_id": user_id,        # Tracks WHO paid
            "plan_type": plan["plan_type"], # displays the plan type in the payment success page
            "quantity": plan["quantity"],
        },
    }

    response = requests.post(
        "https://api.paystack.co/transaction/initialize",
        json=payload,
        headers=headers,
    )

    result = response.json()
    # print("Status Code:", response.status_code)
    # print("Paystack Response:", result)

    if result.get("status"):
        return redirect(result["data"]["authorization_url"])

    flash("Unable to initialize payment.", "danger")
    return redirect(url_for("plans.plans"))


# ---------------------------------
# Verify Payment
# ---------------------------------
@planpayment_bp.route("/plan/verify")
def verify_payment():

    user_id = session.get("user_id")

    reference = request.args.get("reference")

    if not reference:
        flash("Payment reference not found.", "danger")
        return redirect(url_for("plans.plans"))

    headers = {
        "Authorization": f"Bearer {PAYSTACK_SECRET_KEY}"
    }

    response = requests.get(
        f"https://api.paystack.co/transaction/verify/{reference}",
        headers=headers,
    )

    result = response.json()
    # print("Status Code:", response.status_code)
    # print("Paystack Response:", result)

    if (
        result.get("status")
        and result["data"]["status"] == "success"
    ):

        plan = session.get("plan")

        if not plan:
            flash("Plan session expired.", "danger")
            return redirect(url_for("plans.plans"))

        # Plan type codes
        plan_codes = {
            "2Weeks": "2WKSPLAN",
            "4Weeks": "4WKSPLAN",
            "8Weeks": "8WKSPLAN",
        }

        plan_code = plan_codes.get(
            plan["plan_type"],
            "GEN",
        )

        date_part = datetime.now().strftime("%d%m%y")
        random_part = uuid.uuid4().hex[:5].upper()

        plan_number = (
            f"MATX-{plan_code}-{date_part}-{random_part}"
        )

        # Save to MongoDB
        plan_data = {
            "plan_number": plan_number,
            "payment_reference": reference,
            "firstName": plan["firstName"],
            "lastName": plan["lastName"],
            "email": plan["email"],
            "phone": plan["phone"],
            "user_id": user_id,
            "plan_id": plan["plan_id"],
            "quantity": plan["quantity"],
            "amount": plan["total_price"],
            "payment_status": "Paid",
            "payment_date": datetime.now(),
        }

        # Save plan
        plans_collection.insert_one(plan_data)

        # Clear session
        session.pop("plan", None)

        return render_template(
            "payment_success.html",
            plan_number=plan_number,
            payment=result["data"],
            plan=plan,
        )

    return render_template("payment_failed.html")