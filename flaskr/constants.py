from pathlib import Path
#constants for the names of the diseases and the models path as well.
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
#getting the base directory, where the flaskr folder will be placed.
BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = Path.joinpath(BASE_DIR, "artifacts")

class DiseaseIdentifiers:
    ALZHEIMER = "alzheimer"
    BRAIN_TUMOR = "brain_tumour"
    BREAST_CANCER = "breast_cancer"
    COVID = "covid"
    DIABETES = "diabetes"
    HEART_DISEASE = "heart_disease"
    PNEUMONIA = "pneumonia"

class ModelPaths:
    ALZHEIMER_MODEL = Path.joinpath(ARTIFACTS_DIR, "models", "AlzheimerRfc.pkl")
    BRAIN_TUMOR_MODEL = Path.joinpath(ARTIFACTS_DIR, "models", "BrainTumorDetection.h5")
    BREAST_CANCER_MODEL = Path.joinpath(ARTIFACTS_DIR, "models", "breastCancerRfc.pkl")
    COVID_MODEL = Path.joinpath(ARTIFACTS_DIR, "models", "CovidDetection.h5")
    DIABETES_MODEL = Path.joinpath(ARTIFACTS_DIR, "models", "DiabetesClf.pkl")
    HEART_DISEASES = Path.joinpath(ARTIFACTS_DIR, "models", "HeartDiseaseSVM.pkl")
    PNEUMONIA_MODEL = Path.joinpath(ARTIFACTS_DIR, "models", "PneumoniaDetection.h5")

class ScalerPaths:
    ALZHEIMER_SCALER = Path.joinpath(ARTIFACTS_DIR, "scalers", "alzheimerScaler.sav")
    BREAST_CANCER_SCALER = Path.joinpath(ARTIFACTS_DIR, "scalers", "breastCancerScaler.sav")
    DIABETES_SCALER = Path.joinpath(ARTIFACTS_DIR, "scalers", "diabetesScaler.sav")
    HEART_DISEASE_SCALER = Path.joinpath(ARTIFACTS_DIR, "scalers", "heartDiseaseScaler.sav")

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