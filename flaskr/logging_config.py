import logging

def configure_logging():

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(funcName)s | %(lineno)d | %(name)s | %(message)s")

    console_handler.setFormatter(formatter)
    if console_handler not in logger.handlers:
        logger.addHandler(console_handler)