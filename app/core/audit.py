import logging
from datetime import datetime

logging.basicConfig(filename='audit.log', level=logging.INFO)

def log_change(user_id, action, details=None):
    msg = f"{datetime.utcnow().isoformat()} | user:{user_id} | action:{action} | details:{details}"
    logging.info(msg)
