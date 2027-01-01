import pytest
from sqlalchemy.exc import IntegrityError
from extensions import db
from users import User


# create a fictional user for testing
def create_user(**changes):
    details = {
        "full_name": "Test Student",
        "email": "student@example.com",
        "student_id": "ST001",
        "course": "Computer Science",
        "role": "student"
    }

    details.update(changes)

    user = User(**details)
    user.set_password("TestPassword!2027")

    return user


# check that a valid student can be stored and retrieved
def test_valid_student(test_app):
    user = create_user()

    db.session.add(user)
    db.session.commit()

    saved_user = db.session.get(User, user.id)

    assert saved_user is not None
    assert saved_user.email == "student@example.com"
    assert saved_user.role == "student"
    assert saved_user.is_active is True


# check that duplicate emails are rejected
def test_duplicate_email(test_app):
    db.session.add(create_user())
    db.session.commit()

    db.session.add(create_user(student_id="ST002"))

    with pytest.raises(IntegrityError):
        db.session.commit()

    db.session.rollback()


# check that duplicate student ids are rejected
def test_duplicate_student_id(test_app):
    db.session.add(create_user())
    db.session.commit()

    db.session.add(
        create_user(email="another@example.com")
    )

    with pytest.raises(IntegrityError):
        db.session.commit()

    db.session.rollback()


# check that invalid roles are rejected
def test_invalid_role(test_app):
    db.session.add(create_user(role="invalid"))

    with pytest.raises(IntegrityError):
        db.session.commit()

    db.session.rollback()


# check that students must have a student id
def test_missing_student_id(test_app):
    db.session.add(create_user(student_id=None))

    with pytest.raises(IntegrityError):
        db.session.commit()

    db.session.rollback()


# check that students must have a course
def test_missing_course(test_app):
    db.session.add(create_user(course=None))

    with pytest.raises(IntegrityError):
        db.session.commit()

    db.session.rollback()


# check that staff do not require student details
def test_valid_staff(test_app):
    user = create_user(
        full_name="Test Staff",
        email="staff@example.com",
        role="staff",
        student_id=None,
        course=None
    )

    db.session.add(user)
    db.session.commit()

    assert user.id is not None
    assert user.role == "staff"


# check that administrators do not require student details
def test_valid_admin(test_app):
    user = create_user(
        full_name="Test Admin",
        email="admin@example.com",
        role="admin",
        student_id=None,
        course=None
    )

    db.session.add(user)
    db.session.commit()

    assert user.id is not None
    assert user.role == "admin"