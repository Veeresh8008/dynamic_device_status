import os
from datetime import timedelta

DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/devicemon')
ONLINE_THRESHOLD_SECONDS = int(os.environ.get('ONLINE_THRESHOLD_SECONDS', '90'))