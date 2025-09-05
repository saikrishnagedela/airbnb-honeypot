import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "airbnb-honeypot-secret")
    LOG_FILE = os.environ.get("LOG_FILE", "logs/honeypot.log")
