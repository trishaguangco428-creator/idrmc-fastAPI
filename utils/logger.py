from models.models import ActivityLog


def log_action(db, action: str, log_type: str, user_name: str = "System", urgent: bool = False):
    log = ActivityLog(
        action=action,
        type=log_type,
        user_name=user_name,
        urgent=urgent,
    )
    db.add(log)
    db.commit()