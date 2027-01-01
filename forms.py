from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, Regexp


# student registration form
class RegistrationForm(FlaskForm):

    full_name = StringField(
        "Full name",
        validators=[
            DataRequired(),
            Length(min=2, max=150)
        ]
    )

    student_id = StringField(
        "Student ID",
        validators=[
            DataRequired(),
            Length(max=30),
            Regexp(
                r"^[a-zA-Z0-9-]+$",
                message="Enter a valid student ID"
            )
        ]
    )

    email = StringField(
        "University email",
        validators=[
            DataRequired(),
            Length(max=254),
            Regexp(
                r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                message="Enter a valid email address"
            )
        ]
    )

    course = StringField(
        "Course",
        validators=[
            DataRequired(),
            Length(max=150)
        ]
    )

    registration_code = PasswordField(
        "Registration code",
        validators=[
            DataRequired(),
            Length(min=32, max=32)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(
                min=15,
                max=128,
                message="Password must be between 15 and 128 characters"
            )
        ]
    )

    confirm_password = PasswordField(
        "Confirm password",
        validators=[
            DataRequired(),
            EqualTo(
                "password",
                message="Passwords must match"
            )
        ]
    )

    submit = SubmitField("Register")

# login form for students, staff and administrators
class LoginForm(FlaskForm):

    email = StringField(
        "Email address",
        validators=[
            DataRequired(),
            Length(max=254)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(max=128)
        ]
    )

    submit = SubmitField("Login")

# login form for students, staff and administrators
class LoginForm(FlaskForm):

    email = StringField(
        "Email address",
        validators=[
            DataRequired(),
            Length(max=254)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(max=128)
        ]
    )

    submit = SubmitField("Login")