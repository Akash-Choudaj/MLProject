import logging
import os
from datetime import datetime

# Log file name only
LOG_FILE = f"app_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

# Log directory
LOG_DIR = os.path.join(os.getcwd(), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Full log file path
LOG_FILE_PATH = os.path.join(LOG_DIR, LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format='%(asctime)s - %(levelname)s - [Line:%(lineno)d] - %(message)s',
    level=logging.DEBUG
)

logging.info("Logger initialized successfully!")