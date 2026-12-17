"""Settings of Backend server 2 (the cloud VM).

A small stateless image service: no database, no sessions, no admin.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-not-secret")
DEBUG = os.environ.get("DJANGO_DEBUG", "false").lower() == "true"
ALLOWED_HOSTS = ["*"]  # reached by the phone through the VM's public IP

INSTALLED_APPS = ["imagetools"]
MIDDLEWARE = ["django.middleware.common.CommonMiddleware"]
ROOT_URLCONF = "cloudserver.urls"
WSGI_APPLICATION = "cloudserver.wsgi.application"
DATABASES = {}
USE_TZ = True

# phone photos / generated images: allow up to 10 MB per request
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024

VERSION = (BASE_DIR / "VERSION").read_text().strip() if (BASE_DIR / "VERSION").exists() else "dev"

# every request is printed to stdout -> visible with `docker logs -f backend-cloud`
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"plain": {"format": "%(asctime)s %(levelname)s %(name)s: %(message)s"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "plain"}},
    "loggers": {"imagetools": {"handlers": ["console"], "level": "INFO"}},
}
