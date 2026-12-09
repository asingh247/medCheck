from flask import Blueprint, render_template, jsonify
from .constants import DISEASE_PAGES

disease_bp = Blueprint('disease', __name__)


@disease_bp.route('/<string:disease_name>', methods = ['GET'])
def disease_page(disease_name):
    if disease_name in DISEASE_PAGES.keys():
        return render_template(DISEASE_PAGES.get(disease_name))
    else:
        return jsonify({"error": 404, "message": "disease not found"})