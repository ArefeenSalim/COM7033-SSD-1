import secrets
from datetime import timedelta
from app import create_app
from extensions import db
from students import ApprovedStudent
from users import utc_now


app = create_app()


# add an approved student
def add_student(student_id, full_name, email, course):

    with app.app_context():

        # normalise the student details
        student_id = student_id.strip().upper()
        email = email.strip().lower()

        # check whether the student already exists
        existing_student = ApprovedStudent.query.filter(
            (ApprovedStudent.student_id == student_id) |
            (ApprovedStudent.email == email)
        ).first()

        if existing_student:
            print("Student already exists")
            return

        # generate a secure registration code
        code = secrets.token_urlsafe(24)

        # create the approved student record
        student = ApprovedStudent(
            student_id=student_id,
            full_name=full_name.strip(),
            email=email,
            course=course.strip(),
            expires_at=utc_now().replace(tzinfo=None) + timedelta(days=7)
        )

        # store the hashed registration code
        student.set_code(code)

        db.session.add(student)
        db.session.commit()

        print("Approved student created successfully")
        print("Student ID:", student_id)
        print("Registration code:", code)
        print("Code expires in 7 days")


# add a fictional student
if __name__ == "__main__":
    add_student(
        "ST1001",
        "Sarah Ahmed",
        "sarah.ahmed@example.edu",
        "Computer Science"
    )
    