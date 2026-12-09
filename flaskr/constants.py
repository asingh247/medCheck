
#constants for the names of the diseases and the models path as well.

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

class DiseaseIdentifiers:
    ALZHEIMER = "alzheimer"
    BRAIN_TUMOR = "brain_tumour"
    BREAST_CANCER = "breast_cancer"
    COVID = "covid"
    DIABETES = "diabetes"
    HEART_DISEASE = "heart_disease"
    PNEUMONIA = 'pneumonia'

class ModelPaths:
    ALZHEIMER_MODEL = "flaskr/static/models/AlzheimerRfc.pkl"
    BRAIN_TUMOR_MODEL = "flaskr/static/models/BrainTumorDetection.h5"
    BREAST_CANCER_MODEL = "flaskr/static/models/breastCancerRfc.pkl"
    COVID_MODEL = "flaskr/static/models/CovidDetection.h5"
    DIABETES_MODEL = "flaskr/static/models/DiabetesClf.pkl"
    HEART_DISEASES = "flaskr/static/models/HeartDiseaseSVM.pkl"
    PNEUMONIA_MODEL = "flaskr/static/models/PneumoniaDetection.h5"

class ScalerPaths:
    ALZHEIMER_SCALER = "flaskr/static/scalers/alzheimerScaler.sav"
    BREAST_CANCER_SCALER = "flaskr/static/scalers/breastCancerScaler.sav"
    DIABETES_SCALER = "flaskr/static/scalers/diabetesScaler.sav"
    HEART_DISEASE_SCALER = "flaskr/static/scalers/heartDiseaseScaler.sav"

DISEASE_PAGES = {
    DiseaseIdentifiers.ALZHEIMER: "alzheimer.html",
    DiseaseIdentifiers.BRAIN_TUMOR: "brainTumour.html",
    DiseaseIdentifiers.BREAST_CANCER: "breastCancer.html",
    DiseaseIdentifiers.COVID: "covid.html",
    DiseaseIdentifiers.DIABETES: "diabetes.html",
    DiseaseIdentifiers.HEART_DISEASE: "heartDisease.html",
    DiseaseIdentifiers.PNEUMONIA: "pneumonia.html",
}