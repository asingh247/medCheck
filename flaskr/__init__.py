
from flask import Flask, jsonify, render_template

from .routes import disease_bp

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

    #to check whether the hosted flask application is working or not.
    @app.route('/health')
    def health():
        return jsonify({"status": "ok", "service": "medCheck"})
    
    #landing page
    @app.route('/')
    def home():
        return render_template('index.html')

    #register the blueprint
    app.register_blueprint(disease_bp, url_prefix='/disease')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=False, host='0.0.0.0', port=5000)
