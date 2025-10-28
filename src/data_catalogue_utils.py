
"""Helper functions for SFDB metadata catalogue.

Functions:
- load_env(): loads env vars (supports .env)
- validate_credentials(): checks env vars
- create_metadata_template(): returns a metadata dict with defaults
- export_catalogue(df, path): save dataframe to CSV/JSON

"""
from dotenv import load_dotenv
import os, datetime, json
import pandas as pd

def load_env():
    """Load environment variables from .env if present and return credentials."""
    load_dotenv()
    username = os.getenv('SFDB_USER')
    password = os.getenv('SFDB_PASS')
    host = os.getenv('SFDB_IP')
    return dict(username=username, password=password, host=host)

def validate_credentials(creds):
    """Raise error if any credential is missing."""
    if not creds.get('username') or not creds.get('password') or not creds.get('host'):
        raise EnvironmentError("Missing credentials. Set SFDB_USER, SFDB_PASS, and SFDB_IP in environment or .env file.")

def create_metadata_template(cataloguer_name=None, table_name=None, sector=None):
    """Create a metadata dictionary with sensible defaults."""
    meta = {}
    meta['RecordDate'] = pd.to_datetime(datetime.date.today()).strftime('%Y-%m-%d')
    meta['EntryBy'] = cataloguer_name or ''
    meta['TableName'] = table_name or ''
    meta['Sector'] = sector or ''
    return meta

def export_catalogue(df, out_path_csv=None, out_path_json=None):
    """Export dataframe to csv and/or json. Returns dict with saved paths."""
    saved = {}
    if out_path_csv:
        df.to_csv(out_path_csv, index=False)
        saved['csv'] = out_path_csv
    if out_path_json:
        df.to_json(out_path_json, orient='records', indent=2, date_format='iso')
        saved['json'] = out_path_json
    return saved
