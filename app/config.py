import os

# NOTE: this is the AWS documentation placeholder key, not a real credential.
# It exists only to prove the scanner fires on a PR.
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DB_PASSWORD = "s3cr3t-Prod-Passw0rd-2026"
SAFE_SETTING = os.environ.get("SAFE_SETTING", "hello")
