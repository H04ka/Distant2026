import logging
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s: %(message)s')
logger2 = logging.getLogger("calculator")

def calculator():
    try:
        x = float(input("Введите первое число: "))
        y = float(input("Введите второе число: "))
        op = input("Введите операцию (+, -, *, /): ")
        logger2.debug(f"nigthwalker ввёл числа {x} и {y}, операцию {op}")
        if op == '+':
            result = x + y
        elif op == '-':
            result = x - y
        elif op == '*':
            result = x * y
        elif op == '/':
            if y == 0:
                logger2.warning("nigthwalker пытается делить на ноль")
                print("Ошибка: деление на ноль")
                return
            result = x / y
        else:
            logger2.error("Введена недопустимая операция")
            print("Ошибка: недопустимая операция")
            return
        logger2.info(f"Результат операции: {result}")
        print(f"Результат: {result}")
    except ValueError:
        logger2.error("Введено не число")

calculator()