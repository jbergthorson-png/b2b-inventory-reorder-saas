import os
import json
from pathlib import Path

def load_env():
    return {
        "AWS_REGION": os.getenv("AWS_REGION"),
        "DDB_TABLE": os.getenv("DDB_TABLE"),
        "S3_BUCKET": os.getenv("S3_BUCKET"),
        "STRIPE_SECRET_KEY": os.getenv("STRIPE_SECRET_KEY"),
        "STRIPE_WEBHOOK_SECRET": os.getenv("STRIPE_WEBHOOK_SECRET"),
        "STRIPE_PRICE_ID": os.getenv("STRIPE_PRICE_ID"),
        "CRON_SECRET": os.getenv("CRON_SECRET"),
        "APP_BASE_URL": os.getenv("APP_BASE_URL"),
        "LOCAL_DEV_MODE": os.getenv("LOCAL_DEV_MODE", "false").lower() == "true",
    }

def load_local_db():
    local_path = Path(__file__).parent.parent / "data" / "local_db.json"
    if local_path.is_file():
        return json.loads(local_path.read_text())
    return {}

class Settings:
    def __init__(self):
        self.settings = load_env()
        if self.settings["LOCAL_DEV_MODE"]:
            self._local_db = load_local_db()
        else:
            self._local_db = {}

    @property
    def aws_region(self):
        return self.settings["AWS_REGION"]

    @property
    def ddb_table(self):
        return self.settings["DDB_TABLE"]

    @property
    def s3_bucket(self):
        return self.settings["S3_BUCKET"]

    @property
    def stripe_secret_key(self):
        return self.settings["STRIPE_SECRET_KEY"]

    @property
    def stripe_webhook_secret(self):
        return self.settings["STRIPE_WEBHOOK_SECRET"]

    @property
    def stripe_price_id(self):
        return self.settings["STRIPE_PRICE_ID"]

    @property
    def cron_secret(self):
        return self.settings["CRON_SECRET"]

    @property
    def app_base_url(self):
        return self.settings["APP_BASE_URL"]

    @property
    def local_dev_mode(self):
        return self.settings["LOCAL_DEV_MODE"]

    @property
    def local_db(self):
        return self._local_db

settings = Settings()