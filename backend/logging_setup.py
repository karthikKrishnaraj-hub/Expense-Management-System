# import logging
#
#
# def setup_logger(name, log_file='server.log', level=logging.DEBUG):
#     # Create a custom logger
#     logger = logging.getLogger('db_helper')
#
#     # config the custom logger
#     logger.setLevel(logging.DEBUG)
#     file_handler = logging.FileHandler('server.log')
#     formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
#     file_handler.setFormatter(formatter)
#     logger.addHandler(file_handler)

import logging

def setup_logger(name):
    logger = logging.getLogger(name)
    if not logger.handlers:  # prevent duplicate handlers
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
