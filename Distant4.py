import logging
logging.root.handlers = []
logger4 = logging.getLogger("my_app")
logger4.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_format = '[%(levelname)s] >> %(message)s'
console_handler.setFormatter(logging.Formatter(console_format))
logger4.addHandler(console_handler)

file_handler4 = logging.FileHandler("detailed.log", mode='w', encoding='utf-8')
file_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s - (%(filename)s:%(lineno)d)'
file_handler4.setFormatter(logging.Formatter(file_format))
logger4.addHandler(file_handler4)

logger4.debug("Отладочное сообщение")
logger4.info("Информационное сообщение")
logger4.warning("Предупреждение")
logger4.error("Ошибка")