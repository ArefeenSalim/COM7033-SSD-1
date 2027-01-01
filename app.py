from flask import Flask
from config import Config
from extensions import db


# create and configure the flask application
def create_app():
    app = Flask(__name__)

    # load application configuration
    app.config.from_object(Config)

    # prevent startup without a secret key
    if not app.config["SECRET_KEY"]:
        raise RuntimeError("SECRET_KEY is not configured")

    # connect the database extension
    db.init_app(app)

    # temporary homepage
    @app.get("/")
    def home():
        return "Student Support Case Management System"

    return app


# start the local development server
if __name__ == "__main__":
    app = create_app()
    app.run()