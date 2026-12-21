# MedCheck

MedCheck is an educational Flask application demonstrating machine-learning
screening examples for tabular health data and medical images. It is not a
medical diagnostic tool; users should consult a qualified healthcare
professional about health concerns.

## Supported screening examples

- Alzheimer's disease
- Brain tumour
- Breast cancer
- COVID-19
- Diabetes
- Heart disease
- Pneumonia

## Technology

- Python 3.11+
- Flask
- NumPy and scikit-learn
- TensorFlow / Keras
- Pillow
- HTML templates

## Project layout

```text
.
├── flaskr/
│   ├── __init__.py          # Flask application factory and app-level routes
│   ├── constants.py         # Disease metadata and model/scaler paths
│   ├── controller.py        # Prediction and model helper functions
│   ├── routes.py            # Disease pages and prediction endpoints
│   ├── utils.py             # Upload and input helpers
│   ├── requirements.in      # Direct dependencies
│   ├── requirements.txt     # Compiled dependency versions
│   ├── static/
│   │   ├── images/
│   │   ├── models/          # Trained model artifacts
│   │   └── scalers/         # Fitted preprocessing scalers
│   ├── templates/           # Jinja/HTML pages
│   └── uploads/             # Uploaded images, created as needed
├── tests/                   # Location for automated tests
├── dockerfile
├── compose.yaml
└── README.md
```

The model and scaler files must be present in `flaskr/static/models/` and
`flaskr/static/scalers/` using the filenames configured in
`flaskr/constants.py`. The image upload directory is created when needed.

## Local setup

Run these commands from the repository root.

1. Create and activate a virtual environment using Python 3.11.x

   On Windows:

   ```powershell
   py -3.11 -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   On macOS or Linux:

   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate
   ```

2. Install the pinned dependencies:

   ```bash
   python -m pip install -r flaskr/requirements.txt
   ```

3. Start the development server:

   ```bash
   python -m flask --app flaskr run
   ```

4. Open <http://127.0.0.1:5000/>.

The application also exposes a health endpoint at `/health`. Disease pages are
available under `/disease/<disease_name>`, and their forms submit predictions
under `/disease/predict/<disease_name>`.

## Running the application via docker

If you have docker in your system, you just have to run the docker compose file. It will create the docker image and create a container.
use the command, when the terminal is pointing to the root folder, i.e., medCheck
   ```bash
   docker compose up --build
   ```

## Notes

- The project is for educational and portfolio use, not clinical decision-making.
- Uploaded images are stored locally under `flaskr/uploads/`; avoid using
  identifiable or sensitive patient data.
- The Docker files are present in the repository, but container deployment
  instructions are not yet provided.
