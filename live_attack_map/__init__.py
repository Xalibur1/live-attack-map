from flask import Flask


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_mapping(
        SECRET_KEY='dev',
    )

    @app.route('/')
    def index():
        return 'Live Attack Map — Hello world'

    return app
