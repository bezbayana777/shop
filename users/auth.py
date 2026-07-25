import os

from authx import AuthXConfig, AuthX
from dotenv import load_dotenv

load_dotenv()

config = AuthXConfig()
config.JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
config.JWT_TOKEN_LOCATION = ['cookies']

auth = AuthX(config)

