from datetime import datetime, timezone
from config import ONLINE_THRESHOLD_SECONDS

def is_online(last_ts, threshold_seconds=ONLINE_THRESHOLD_SECONDS):
    if not last_ts:
        return False
    now = datetime.now(timezone.utc)
    return (now - last_ts).total_seconds() <= threshold_seconds