from flask import Blueprint, render_template, redirect, url_for, flash, session
from flask_login import login_user, current_user
from sqlalchemy import update
from sqlalchemy.exc import IntegrityError
from extensions import db, limiter, login_manager
from forms import RegistrationForm, LoginForm
from students import ApprovedStudent
from users import User, utc_now


# authentication routes
auth = Blueprint("auth", __name__)
# load the authenticated user from the database
@login_manager.user_loader
def load_user(user_id):

    try:
        user = db.session.get(User, int(user_id))
    except (ValueError, TypeError):
        return None

    if user is None or not user.is_active:
        return None

    return user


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

        flash("Account created successfully. Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html", form=form)
# account login
@auth.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute", methods=["POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("home"))

    form = LoginForm()

    if form.validate_on_submit():

        # normalise the email address
        email = form.email.data.strip().lower()

        # find the user account
        user = User.query.filter_by(email=email).first()

        # verify the account and password
        if (
            user is None
            or not user.check_password(form.password.data)
            or not user.is_active
        ):
            flash("Invalid email or password.", "error")
            return render_template("login.html", form=form)

        # clear the previous session
        session.clear()

        # create an authenticated session
        login_user(user, remember=False)
        session.permanent = True

        flash("Login successful.", "success")

        return redirect(url_for("home"))

    return render_template("login.html", form=form)