import logging
import json

logging.root.handlers = []
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger6 = logging.getLogger("json_loader")

def load_json_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        logger6.info(f"Файл {filename} успешно загружен")
        return data
    except FileNotFoundError:
        logger6.error(f"Файл {filename} кирилл жаба шнейне")
    except json.JSONDecodeError:
        logger6.critical(f"Файл {filename} полный пепе гад вата фа ", exc_info=True)

load_json_file("pepe_kirill_gad.json")