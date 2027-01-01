from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db
from users import utc_now


# approved student records for registration
class ApprovedStudent(db.Model):

    __tablename__ = "approved_students"

    # student information
    student_id = db.Column(db.String(30), primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(254), unique=True, nullable=False)
    course = db.Column(db.String(150), nullable=False)

    # registration code details
    code_hash = db.Column(db.String(255), nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    is_registered = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    # hash the registration code
    def set_code(self, code):
        self.code_hash = generate_password_hash(
            code,
            method="scrypt"
        )

    # check the registration code
    def check_code(self, code):
        if self.is_registered:
            return False

        if self.expires_at <= utc_now().replace(tzinfo=None):
            return False

        return check_password_hash(self.code_hash, code)