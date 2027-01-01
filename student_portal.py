from flask import Blueprint, render_template, abort
from flask_login import login_required, current_user


# student portal routes
student_portal = Blueprint(
    "student_portal",
    __name__,
    url_prefix="/student"
)


# student dashboard
@student_portal.route("/dashboard")
@login_required
def dashboard():

    # restrict access to active student accounts
    if current_user.role != "student" or not current_user.is_active:
        abort(403)

    # temporary statistics until mongodb is connected
    return render_template(
        "student/dashboard.html",
        total_requests=0,
        new_requests=0,
        in_progress_requests=0,
        closed_requests=0
    )