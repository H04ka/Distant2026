import logging
logging.root.handlers = []
root_logger = logging.getLogger()
root_logger.setLevel(logging.WARNING)
file_handler_root = logging.FileHandler("warnings.log", mode='w', encoding='utf-8')
file_handler_root.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
root_logger.addHandler(file_handler_root)

security_logger = logging.getLogger("app.security")
security_logger.setLevel(logging.INFO)
file_handler_security = logging.FileHandler("security.log", mode='w', encoding='utf-8')
file_handler_security.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
security_logger.addHandler(file_handler_security)

security_logger.warning("Внимание!")
security_logger.info("Kirill в ruste")