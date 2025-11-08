from flask import Flask, send_from_directory
from db import db
from config import DATABASE_URL, ONLINE_THRESHOLD_SECONDS

def create_app():
    app = Flask(__name__, static_folder='frontend', static_url_path='/')
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['ONLINE_THRESHOLD_SECONDS'] = ONLINE_THRESHOLD_SECONDS
    db.init_app(app)
    from api.routes import bp as api_bp
    app.register_blueprint(api_bp)
    @app.route('/')
    def index():
        return send_from_directory('frontend', 'index.html')
    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)