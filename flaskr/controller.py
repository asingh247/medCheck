import numpy as np
from keras.preprocessing import image

def model_predict(file_path, model):
    img = image.load_img(file_path, target_size=(200, 200))
    img_array = image.img_to_array(img, dtype=float)
    img_array = np.expand_dims(img_array, axis=0)
    preds = model.predict(img_array, verbose=0)
    return preds


def prediction_message(prediction_value, result):
    if prediction_value >= 0.5:
        return (
            f'The model did not flag a likely indication of {result} based on the '
            'information provided. This does not rule out a medical condition.'
        )
    return (
        f'The model flagged a possible indication associated with {result}. '
        'This is not a diagnosis. Please consult a qualified healthcare professional '
        'if you have concerns.'
    )

def predict_disease(checkup):
    pass