
from flask import Flask, jsonify, render_template

from .routes import disease_bp

def create_app():
    """Create the Flask application and register its routes."""
    app = Flask(__name__, instance_relative_config=True)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

    # Check whether the hosted Flask application is responding.
    @app.route('/health')
    def health():
        """Return a simple application health status."""
        return jsonify({"status": "ok", "service": "medCheck"})
    
    # Landing page.
    @app.route('/')
    def home():
        """Render the home page."""
        return render_template('index.html')

    # Register disease pages and prediction routes.
    app.register_blueprint(disease_bp, url_prefix='/disease')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=False, host='0.0.0.0', port=5000)
