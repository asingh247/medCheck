import logging
from pathlib import Path
from .constants import LOGS_DIR, APPLICATION_LOG_FILE, ERROR_LOG_FILE

def configure_logging() -> None:

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(funcName)s | %(lineno)d | %(name)s | %(message)s")

    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    def add_handler( name: str, level: int,
                    file_path: Path | None = None) -> None:

        if any(handler.name == name for handler in root_logger.handlers):
            return
        
        if file_path is not None:
            handler = logging.FileHandler(file_path, encoding='utf-8')
        else:
            handler = logging.StreamHandler()

        handler.set_name(name)
        handler.setLevel(level)
        handler.setFormatter(formatter)
        root_logger.addHandler(handler)

    add_handler(name="medcheck.console", level=logging.INFO)

    add_handler(name="medcheck.application.file", level=logging.DEBUG, file_path=APPLICATION_LOG_FILE)

    add_handler(name="medcheck.error.file", level=logging.ERROR, file_path=ERROR_LOG_FILE)