from flask import Blueprint, render_template, jsonify, request
from .constants import MEDCHECK_DISEASE_DICT
from .utils import validate_input_file
from .controller import predict_via_ml, predict_via_cnn

disease_bp = Blueprint('disease', __name__)
medcheck_disease_name_list = MEDCHECK_DISEASE_DICT.keys()

@disease_bp.route('/<string:disease_name>', methods = ['GET'])
def disease_page(disease_name):
    
    if disease_name in medcheck_disease_name_list:
        page_name = MEDCHECK_DISEASE_DICT[disease_name]["page"]
        return render_template(page_name)
    else:
        return jsonify({"error": 404, "message": "disease not found"})

@disease_bp.route('/predict/<string:checkup>', methods=['POST'])
def predict(checkup):

    if checkup in medcheck_disease_name_list:
        disease_metadata = MEDCHECK_DISEASE_DICT[checkup]
        disease_name = disease_metadata["display_name"]
        html_page = disease_metadata['page']
        model_type = disease_metadata['model_type']

        if model_type == "CNN":
            input_file = request.files.get('file')
            file_validation_response = validate_input_file(input_file)
            if file_validation_response:
                return render_template(html_page, result = file_validation_response)
            prediction_result = predict_via_cnn(disease_name, input_file, disease_metadata)
            return render_template(html_page, result = prediction_result)
        else:
            #validation logic call for ml models goes over here.
            prediction_result = predict_via_ml(disease_name, disease_metadata, request)
            return render_template(html_page, result = prediction_result)
        
    else:
        return jsonify({"message":'Invalid disease type', "error": 400})