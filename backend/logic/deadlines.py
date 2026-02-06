from datetime import datetime

def deadline_status(end_date_str):
    """
    end_date_str format: YYYY-MM-DD
    """
    today = datetime.today().date()
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()

    days_left = (end_date - today).days

    if days_left < 0:
        return {
            "expired": True,
            "days_left": days_left,
            "urgency": "expired"
        }

    if days_left <= 7:
        urgency = "critical"   # 🔴
    elif days_left <= 30:
        urgency = "warning"    # 🟡
    else:
        urgency = "safe"       # 🟢

    return {
        "expired": False,
        "days_left": days_left,
        "urgency": urgency
    }
