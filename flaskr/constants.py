import os
#constants for the names of the diseases and the models path as well.
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class DiseaseIdentifiers:
    ALZHEIMER = "alzheimer"
    BRAIN_TUMOR = "brain_tumour"
    BREAST_CANCER = "breast_cancer"
    COVID = "covid"
    DIABETES = "diabetes"
    HEART_DISEASE = "heart_disease"
    PNEUMONIA = "pneumonia"

class ModelPaths:
    ALZHEIMER_MODEL = os.path.join(BASE_DIR, "static", "models", "AlzheimerRfc.pkl")
    BRAIN_TUMOR_MODEL = os.path.join(BASE_DIR, "static", "models", "BrainTumorDetection.h5")
    BREAST_CANCER_MODEL = os.path.join(BASE_DIR, "static", "models", "breastCancerRfc.pkl")
    COVID_MODEL = os.path.join(BASE_DIR, "static", "models", "CovidDetection.h5")
    DIABETES_MODEL = os.path.join(BASE_DIR, "static", "models", "DiabetesClf.pkl")
    HEART_DISEASES = os.path.join(BASE_DIR, "static", "models", "HeartDiseaseSVM.pkl")
    PNEUMONIA_MODEL = os.path.join(BASE_DIR, "static", "models", "PneumoniaDetection.h5")

class ScalerPaths:
    ALZHEIMER_SCALER = os.path.join(BASE_DIR, "static", "scalers", "alzheimerScaler.sav")
    BREAST_CANCER_SCALER = os.path.join(BASE_DIR, "static", "scalers", "breastCancerScaler.sav")
    DIABETES_SCALER = os.path.join(BASE_DIR, "static", "scalers", "diabetesScaler.sav")
    HEART_DISEASE_SCALER = os.path.join(BASE_DIR, "static", "scalers", "heartDiseaseScaler.sav")

MEDCHECK_DISEASE_DICT = {
    DiseaseIdentifiers.ALZHEIMER: {
        "display_name": "Alzheimer's disease",
        "page": "alzheimer.html",
        "model_path": ModelPaths.ALZHEIMER_MODEL,
        "scaler_path": ScalerPaths.ALZHEIMER_SCALER,
        "model_type":"ML"
    },
    DiseaseIdentifiers.BRAIN_TUMOR: {
        "display_name": "Brain Tumour",
        "page": "brainTumour.html",
        "model_path": ModelPaths.BRAIN_TUMOR_MODEL,
        "scaler_path": None,
        "model_type":"CNN"
    },
    DiseaseIdentifiers.BREAST_CANCER: {
        "display_name": "Breast Cancer",
        "page": "breastCancer.html",
        "model_path": ModelPaths.BREAST_CANCER_MODEL,
        "scaler_path": ScalerPaths.BREAST_CANCER_SCALER,
        "model_type": "ML"
    },
    DiseaseIdentifiers.COVID: {
        "display_name": "COVID-19",
        "page": "covid.html",
        "model_path": ModelPaths.COVID_MODEL,
        "scaler_path": None,
        "model_type":"CNN"
    },
    DiseaseIdentifiers.DIABETES: {
        "display_name": "Diabetes",
        "page": "diabetes.html",
        "model_path": ModelPaths.DIABETES_MODEL,
        "scaler_path": ScalerPaths.DIABETES_SCALER,
        "model_type": "ML"
    },
    DiseaseIdentifiers.HEART_DISEASE: {
        "display_name": "Heart Disease",
        "page": "heartDisease.html",
        "model_path": ModelPaths.HEART_DISEASES,
        "scaler_path": ScalerPaths.HEART_DISEASE_SCALER,
        "model_type": "ML"
    },
    DiseaseIdentifiers.PNEUMONIA: {
        "display_name": "Pneumonia",
        "page": "pneumonia.html",
        "model_path": ModelPaths.PNEUMONIA_MODEL,
        "scaler_path": None,
        "model_type": "CNN"
    },
}