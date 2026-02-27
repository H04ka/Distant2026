import logging

logging.root.handlers = []
logging.basicConfig(level=logging.INFO, format='%(name)s - %(levelname)s - %(message)s')
logger_main = logging.getLogger(__name__)
logger_main.setLevel(logging.DEBUG)
urllib3_logger = logging.getLogger("JabaKirill")
urllib3_logger.setLevel(logging.WARNING)
fake_urllib_logger = logging.getLogger("JabaKirill.connectionpool")
fake_urllib_logger.debug("Это сообщение от JabaKirill (DEBUG)")
fake_urllib_logger.warning("Это предупреждение от JabaKirill (WARNING)")
logger_main.debug("Отладочное сообщение основного модуля (будет выведено)")
logger_main.info("Информационное сообщение основного модуля")