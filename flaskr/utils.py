#this contains the helper functions that are used in the views and controller files.
from .constants import ALLOWED_EXTENSIONS
from werkzeug.utils import secure_filename
import os

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def validate_input_file(input_file):
    if input_file is None or input_file.filename == '':
        return 'Please upload an image for diagnosis.'

    if not allowed_file(input_file.filename):
        return 'Please upload a valid image file (.png, .jpg, .jpeg).'

def upload_input_file(input_file):

    upload_dir = os.path.join(os.path.dirname(__file__), 'uploads')
    os.makedirs(upload_dir, exist_ok=True)
    filename = secure_filename(input_file.filename)
    input_file_path = os.path.join(upload_dir, filename)
    input_file.save(input_file_path)

    return input_file_path