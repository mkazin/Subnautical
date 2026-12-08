import configparser
import os

parser = configparser.RawConfigParser()
parser.read('config/subnautical.conf')

db_user = os.getenv('DB_USER') or parser.get('DB', 'user')
db_password = os.getenv('DB_PASSWORD') or parser.get('DB', 'password')
db_name = os.getenv('DB_NAME') or parser.get('DB', 'database')
db_hostname = os.getenv('DB_HOST') or parser.get('DB', 'hostname')

app_host = os.getenv('APP_HOST') or parser.get('Server', 'host')
app_port = os.getenv('APP_PORT') or parser.get('Server', 'port')
app_domain = os.getenv('APP_DOMAIN') or parser.get('Server', 'domain')

GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID') or parser.get('OAUTH', "GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET') or parser.get('OAUTH', "GOOGLE_CLIENT_SECRET")
GOOGLE_DISCOVERY_URL = (
    "https://accounts.google.com/.well-known/openid-configuration"
)

db_config = {
    'host': f"mongodb+srv://{db_hostname}/",
    'db': f"{db_name}",
    'username': db_user,
    'password': db_password,
    'port': 27017,
    'alias': 'default'
}
web_config = {
  "web": {
        "client_id": GOOGLE_CLIENT_ID,
        "client_secret": GOOGLE_CLIENT_SECRET,
        "project_id": "subnauticalchart",
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "redirect_uris": [
            f"http://127.0.0.1:{app_port}/callback",
            f"https://{app_domain}/callback"
        ],
        "javascript_origins": [
            f"http://{app_domain}",
            f"https://{app_domain}"
        ]
    }
}
app_config = {
    'ROOT_PATH': os.path.dirname(os.path.abspath(__file__))
}
