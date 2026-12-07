import configparser
import os

parser = configparser.RawConfigParser()
parser.read('config/subnautical.conf')

db_user = parser.get('DB', 'user')
db_password = parser.get('DB', 'password')
db_name = parser.get('DB', 'database')
db_hostname = parser.get('DB', 'hostname')

app_host = parser.get('Server', 'host')
app_port = parser.get('Server', 'port')
app_domain = parser.get('Server', 'domain')

GOOGLE_CLIENT_ID = parser.get('OAUTH', "GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = parser.get('OAUTH', "GOOGLE_CLIENT_SECRET")
GOOGLE_DISCOVERY_URL = (
    "https://accounts.google.com/.well-known/openid-configuration"
)

db_config = {
    'host': f"{db_hostname}",
    'db': f"{db_name}",
    'username': db_user,
    'password': db_password,
    'port': 27017,
    'alias': 'default'
}
app_config = {
    'ROOT_PATH': os.path.dirname(os.path.abspath(__file__))
}
