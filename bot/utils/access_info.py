from .zoneinfo import zoneinfo
from datetime import datetime, timezone

def format_access_info(user):
    access_status = {
        "is_active": user.has_active_access(),
        "expire_date": user.access_expire_date.astimezone(zoneinfo).strftime("%d.%m.%Y, %H:%M"),
        "day_difference": abs((user.access_expire_date - datetime.now(timezone.utc)).days)
    }
    
    return access_status