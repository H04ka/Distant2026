import logging

logging.basicConfig(level=logging.WARNING)

def log_call(func):
    def wrapper(*args, **kwargs):
        logging.debug(f"Вызвана функция {func.__name__} с args={args}, kwargs={kwargs}")
        try:
            result = func(*args, **kwargs)
            logging.info(f"Функция {func.__name__} вернула {result}")
            return result
        except Exception as e:
            logging.error(f"Ошибка в {func.__name__}: {e}")
            raise
    return wrapper

@log_call
def calc(x, y):
    logging.debug(f"x={x}, y={y}")
    if y == 0:
        logging.error("Деление на ноль")
        return None
    return x / y

@log_call
def process(data):
    logging.info("Начало обработки")
    result = calc(data[0], data[1])
    logging.info(f"Результат: {result}")
    return result

nums = [10, 0]
process(nums)