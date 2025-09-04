import logging
import os
from logging.handlers import RotatingFileHandler
from logging.handlers import TimedRotatingFileHandler

def init_logger(logger_name, logs_dir, progress_log='progress.log', error_log='error.log'):
    """
    It initializes logger object
    :return: None
    """

    logs_dir = os.path.join(logs_dir, logger_name)
    try:
        if not os.path.exists(logs_dir):
            os.makedirs(logs_dir)
    except Exception as ex:
        error = "Exception '%s' Occurred while Initializing logger object." % ex
        return False, error

    all_logs = os.path.join(logs_dir, progress_log)
    err_logs = os.path.join(logs_dir, error_log)
    logger = get_timed_logger(all_logs, err_logs)
    return True, logger




def get_timed_logger(all_log, error_log):

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    handler = logging.StreamHandler()
    handler.setLevel(logging.INFO)
    formatter = logging.Formatter("[%(levelname)s %(asctime)s] %(filename)s: %(lineno)d - %(message)s", "%Y-%m-%d %H:%M:%S")
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    handler = TimedRotatingFileHandler(error_log,when="midnight",interval=3,backupCount=5)

    handler.setLevel(logging.ERROR)
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    handler = TimedRotatingFileHandler(all_log,when="midnight", interval=3,backupCount=5)

    handler.setLevel(logging.DEBUG)
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


def get_sized_logger(all_log, error_log, size=2048000000):

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    handler = logging.StreamHandler()
    handler.setLevel(logging.INFO)
    formatter = logging.Formatter("[%(levelname)s %(asctime)s] %(filename)s: %(lineno)d - %(message)s", "%Y-%m-%d %H:%M:%S")
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    handler = RotatingFileHandler(error_log, maxBytes=size,backupCount=50)

    handler.setLevel(logging.ERROR)
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    handler = RotatingFileHandler(all_log, maxBytes=size,backupCount=50)

    handler.setLevel(logging.DEBUG)
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


def get_logger(all_log, error_log, append=1):

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    handler = logging.StreamHandler()
    handler.setLevel(logging.INFO)
    formatter = logging.Formatter("[%(levelname)s %(asctime)s] %(filename)s: %(lineno)d - %(message)s", "%Y-%m-%d %H:%M:%S")
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    if append == 1:
        handler = logging.FileHandler(error_log)
    else:
        handler = logging.FileHandler(error_log, "w")
    handler.setLevel(logging.ERROR)
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    if append == 1:
        handler = logging.FileHandler(all_log)
    else:
        handler = logging.FileHandler(all_log, "w")
    handler.setLevel(logging.DEBUG)
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


def close_logging():

    logging.shutdown()
