# TNeGA Data Catalogue

**SFDB Metadata Catalogue** — cleaned and packaged for GitHub publication.

**Author:** Anuja Venkatachalam, J-PAL SA

## Project structure
```
/tnega-data-catalogue/
├── notebooks/               # Cleaned Jupyter notebook for interactive use
├── src/                     # Reusable helper modules
├── data/                    # (Optional) sample or placeholder data
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Purpose
This repository produces a dataset- and field-level metadata catalogue for the SFDB (staging/production data repository).
The notebook contains steps to connect (via environment variables), extract schema and field-level metadata, and export the catalogue as CSV/JSON.

## Usage
1. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Create a `.env` file with the following variables (do **not** commit it):
```
SFDB_USER=your_username
SFDB_PASS=your_password
SFDB_IP=your_server_ip_or_host
```

3. Run the notebook `notebooks/Data_Catalogue.ipynb` in Jupyter or JupyterLab.

## License
MIT
