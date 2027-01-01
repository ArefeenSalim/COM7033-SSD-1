from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

# initialise the database extension
db = SQLAlchemy()

# initialise csrf protection
csrf = CSRFProtect()

# initialise rate limiting
limiter = Limiter(
    key_func=get_remote_address,
    storage_uri="memory://"
)