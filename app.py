from flask import Flask


# create the flask application
def create_app():
    app = Flask(__name__)

    # temporary homepage
    @app.get("/")
    def home():
        return "Student Support Case Management System"

    return app


# start the local development server
if __name__ == "__main__":
    app = create_app()
    app.run()