import numpy as np
from keras.preprocessing import image
from keras.models import load_model
from .utils import upload_input_file
from .constants import MEDCHECK_DISEASE_DICT
import pickle

def model_predict(file_path, model):
    img = image.load_img(file_path, target_size=(200, 200))
    img_array = image.img_to_array(img, dtype=float)
    img_array = np.expand_dims(img_array, axis=0)
    preds = model.predict(img_array, verbose=0)
    return preds

def prediction_message(prediction_value, disease_name):
    if prediction_value >= 0.8:
        return(f"""The model did not flag a likely indication of {disease_name} based on the information provided. 
        This does not rule out a medical condition.""")
    
    return(f"""The model flagged a possible indication associated with {disease_name}. This is not a diagnosis.
        Please consult a qualified healthcare professional if you have concerns.""")

def predict_via_cnn(disease_name,input_file, disease_metadata):
    model = load_model(disease_metadata["model_path"])
    input_file_path = upload_input_file(input_file=input_file)
    preds = model_predict(input_file_path, model)
    prediction_array = np.asarray(preds)
    prediction_value = float(prediction_array.reshape(-1)[0])
    return prediction_message(prediction_value, disease_name)

def predict_via_ml(disease_name, disease_details, request):
    model = pickle.load(open(disease_details['model_path'], 'rb'))
    scaler = pickle.load(open(disease_details['scaler_path'],'rb'))
    features = [float(value) for value in request.form.values()]
    array_features = np.asarray(features, dtype=float).reshape(1, -1)
    scaled_features = scaler.transform(array_features)
    prediction = model.predict(scaled_features)
    prediction_value = float(np.squeeze(prediction))
    return prediction_message(prediction_value, disease_name)