import os

# Credentials come from the environment. Nothing sensitive is committed.
AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY")
DB_PASSWORD = os.environ.get("DB_PASSWORD")
SAFE_SETTING = os.environ.get("SAFE_SETTING", "hello")
