import logging
import logging.handlers


def configure_logging(log_file_path: str):
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # Formatter
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s - %(message)s")

    # Console handler
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    # Rotating file handler
    fh = logging.handlers.RotatingFileHandler(log_file_path, maxBytes=5_000_000, backupCount=3)
    fh.setFormatter(fmt)
    logger.addHandler(fh)
