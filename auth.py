from flask import Blueprint, render_template, redirect, url_for, flash
from sqlalchemy import update
from sqlalchemy.exc import IntegrityError
from extensions import db, limiter
from forms import RegistrationForm
from students import ApprovedStudent
from users import User, utc_now


# authentication routes
auth = Blueprint("auth", __name__)


# student registration
@auth.route("/register", methods=["GET", "POST"])
@limiter.limit("5 per minute", methods=["POST"])
def register():

    form = RegistrationForm()

    if form.validate_on_submit():

        # normalise the submitted details
        student_id = form.student_id.data.strip().upper()
        email = form.email.data.strip().lower()
        full_name = form.full_name.data.strip()
        course = form.course.data.strip()

        # find the approved student record
        student = db.session.get(ApprovedStudent, student_id)

        # verify student eligibility and registration code
        if (
            student is None
            or student.email != email
            or student.full_name.casefold() != full_name.casefold()
            or student.course.casefold() != course.casefold()
            or not student.check_code(form.registration_code.data)
        ):
            flash("Invalid registration details or code.", "error")
            return render_template("register.html", form=form)

        # check for an existing account
        existing_user = User.query.filter(
            (User.email == email) |
            (User.student_id == student_id)
        ).first()

        if existing_user:
            flash("Unable to complete registration.", "error")
            return render_template("register.html", form=form)

        # create the student account
        user = User(
            full_name=student.full_name,
            email=student.email,
            student_id=student.student_id,
            course=student.course,
            role="student"
        )

        user.set_password(form.password.data)

        try:

            # mark the registration code as used
            result = db.session.execute(
                update(ApprovedStudent)
                .where(
                    ApprovedStudent.student_id == student_id,
                    ApprovedStudent.is_registered.is_(False),
                    ApprovedStudent.code_hash == student.code_hash,
                    ApprovedStudent.expires_at >
                    utc_now().replace(tzinfo=None)
                )
                .values(is_registered=True)
            )

            # prevent simultaneous registration attempts
            if result.rowcount != 1:
                db.session.rollback()
                flash("Unable to complete registration.", "error")
                return render_template("register.html", form=form)

            # save both changes in one transaction
            db.session.add(user)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()
            flash("Unable to complete registration.", "error")
            return render_template("register.html", form=form)

        flash("Account created successfully.", "success")
        return redirect(url_for("auth.register"))

    return render_template("register.html", form=form)