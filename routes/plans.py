from flask import Blueprint, render_template, request, flash, redirect, url_for, session
import uuid

plans_bp = Blueprint("plans", __name__)

PLAN_TYPES = [
    {   
        "plan_id": "2_weeks",
        "name": "2 Weeks",
        "amount": "₦2,000",
        "badge": "Best for short-term support",
        "features": ["Includes all Maternix services for 2 weeks", "WhatsApp support", "Phone consultations", "Ride to your antenatal appointment"],
    },
    {
        "plan_id": "4_weeks",
        "name": "4 Weeks",
        "amount": "₦3,500",
        "badge": "Popular for early pregnancy",
        "features": ["Includes all Maternix services for 4 weeks", "WhatsApp support", "Phone consultations", "Ride to your antenatal appointment"],
    },
    {
        "plan_id": "8_weeks",
        "name": "8 Weeks",
        "amount": "₦6,500",
        "badge": "Popular for early - mid pregnancy",
        "features": ["Includes all Maternix services for 8 weeks", "WhatsApp support", "Phone consultations", "Ride to your antenatal appointment"],
    },
]

@plans_bp.route("/plans", methods=["GET", "POST"])
def plans():
    if request.method == "POST":
        plan_type = request.form.get("plan_type", "").strip()
        quantity = request.form.get("quantity", "").strip()
        if not plan_type:
            flash("Please select a plan type.", "danger")
            return redirect(url_for("plans.plans"))

        try:
            quantity = int(quantity)

        except ValueError:
            flash("Invalid quantity.", "danger")
            return redirect(url_for("plans.plans"))

        if quantity <= 0:
            flash("Quantity must be a positive integer.", "danger")
            return redirect(url_for("plans.plans"))

        selected_plan = next((plan for plan in PLAN_TYPES if plan["name"].lower() == plan_type.lower()), None)

        if not selected_plan:
            flash("Selected plan type is not valid.", "danger")
            return redirect(url_for("plans.plans"))

        total_price = quantity * int(selected_plan["amount"].replace("₦", "").replace(",", ""))

        session["plan"] = {
            "firstName": request.form.get("firstName", "").strip(),
            "lastName": request.form.get("lastName", "").strip(),
            "session_id": str(uuid.uuid4()),
            "plan_id": selected_plan["plan_id"],
            "email": request.form.get("email", "").strip(),
            "phone": request.form.get("phone", "").strip(),
            "plan_type": plan_type,
            "quantity": quantity,
            "total_price": total_price
        }
        return redirect(url_for("planpayment.initialize_payment"))

    return render_template("plans.html", plans=PLAN_TYPES)