import os
import logging
import appdirs
from database.db_constants import DatabaseConstants

def setup_logger():
    log_dir = os.path.join(appdirs.user_log_dir(DatabaseConstants.APP_NAME, DatabaseConstants.APP_AUTHOR))
    os.makedirs(log_dir, exist_ok=True)
    
    log_file = os.path.join(log_dir, 'workforce_scheduling.log')
    
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    
    # Handler für Datei
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
    
    logger.addHandler(file_handler)
    return logger