from flask import Flask
from config import Config
from extensions import db, csrf, limiter


# create and configure the flask application
def create_app(test_config=None):
    app = Flask(__name__)

    # load application configuration
    app.config.from_object(Config)

    # override configuration when running tests
    if test_config is not None:
        app.config.update(test_config)

    # prevent startup without a secret key
    if not app.config["SECRET_KEY"]:
        raise RuntimeError("SECRET_KEY is not configured")

    # connect the database extension
    db.init_app(app)
    # enable csrf protection
    csrf.init_app(app)
    # register authentication routes
    # enable rate limiting
    limiter.init_app(app)
    from auth import auth
    app.register_blueprint(auth)

    # temporary homepage
    @app.get("/")
    def home():
        return "Student Support Case Management System"

    return app


# start the local development server
if __name__ == "__main__":
    app = create_app()
    app.run()