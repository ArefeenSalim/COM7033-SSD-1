from users import User


# check that passwords are not stored in plaintext
def test_password_hashing():
    user = User()
    password = "TestPassword!2027"

    user.set_password(password)

    assert user.password_hash != password
    assert user.password_hash.startswith("scrypt:")


# check that the correct password is accepted
def test_correct_password():
    user = User()
    user.set_password("TestPassword!2027")

    assert user.check_password("TestPassword!2027") is True


# check that an incorrect password is rejected
def test_incorrect_password():
    user = User()
    user.set_password("TestPassword!2027")

    assert user.check_password("WrongPassword") is False


# check that identical passwords produce different hashes
def test_unique_password_salts():
    user_one = User()
    user_two = User()

    user_one.set_password("TestPassword!2027")
    user_two.set_password("TestPassword!2027")

    assert user_one.password_hash != user_two.password_hash