import logging

logging.basicConfig(level=logging.WARNING)

def calc(x, y):
    logging.debug(f"x={x}, y={y}")
    if y == 0:
        logging.error("Деление на ноль")
        return None
    return x / y

def process(data):
    logging.info("Начало обработки")
    result = calc(data[0], data[1])
    logging.info(f"Результат: {result}")
    return result

# Использование
nums = [10, 0]
process(nums)