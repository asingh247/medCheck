import logging
from .logging_config import configure_logging
from flask import Flask, jsonify, render_template


logger = logging.getLogger(__name__)

def create_app():
    """Create the Flask application and register its routes."""
    configure_logging()
    logging.info("flask initializing")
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
    try:
        from .routes import disease_bp
        app.register_blueprint(disease_bp, url_prefix='/disease')
    except Exception:
        logging.exception("app initialisation failed")
        raise

    logger.info("app initialisation complete")
    
    return app