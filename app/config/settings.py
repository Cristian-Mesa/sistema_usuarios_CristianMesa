import os
from dotenv import load_dotenv

# Cargamos las variables del archivo .env a las variables de entorno del sistema
load_dotenv()

# Leemos las variables usando os.getenv
APP_NAME = os.getenv("APP_NAME", "Sistema General")
APP_VERSION = os.getenv("APP_VERSION", "1.0")
ADMIN_USER = os.getenv("ADMIN_USER", "admin")