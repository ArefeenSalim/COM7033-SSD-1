from datetime import datetime, timezone
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db


# return the current utc time
def utc_now():
    return datetime.now(timezone.utc)


# user account model for students, staff and administrators
class User(UserMixin, db.Model):

    __tablename__ = "users"

    # account identifier
    id = db.Column(db.Integer, primary_key=True)

    # personal information
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(254), unique=True, nullable=False)

    # student-specific information
    student_id = db.Column(db.String(30), unique=True, nullable=True)
    course = db.Column(db.String(150), nullable=True)

    # authentication and access control
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="student")
    is_active = db.Column(db.Boolean, nullable=False, default=True)

    # account timestamps
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=utc_now,
        onupdate=utc_now
    )

    # enforce valid roles and required student information
    __table_args__ = (
        db.CheckConstraint(
            "role IN ('student', 'staff', 'admin')",
            name="valid_user_role"
        ),
        db.CheckConstraint(
            "role != 'student' OR "
            "(student_id IS NOT NULL AND course IS NOT NULL)",
            name="required_student_details"
        ),
        {"sqlite_autoincrement": True}
    )

    # hash the password before storing it
    def set_password(self, password):
        self.password_hash = generate_password_hash(
            password,
            method="scrypt"
        )

    # verify the password against the stored hash
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)