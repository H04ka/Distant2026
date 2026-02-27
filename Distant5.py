import logging
import logging.config
LOG_CONFIG = {
    'version': 1,
    'formatters': {
        'verbose': {'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'},
        'simple': {'format': '%(levelname)s: %(message)s'}
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'ERROR',
            'formatter': 'simple',
            'stream': 'ext://sys.stdout'
        },
        'file': {
            'class': 'logging.FileHandler',
            'level': 'DEBUG',
            'formatter': 'verbose',
            'filename': 'app_debug.log',
            'mode': 'w',
            'encoding': 'utf-8'
        }
    },
    'root': {
        'level': 'DEBUG',
        'handlers': ['console', 'file']
    },
    'loggers': {
        'data_loader': {
            'level': 'DEBUG',
            'handlers': ['file'],
            'propagate': False
        }
    }
}
logging.config.dictConfig(LOG_CONFIG)
root_logger5 = logging.getLogger()
root_logger5.debug("Корневой debug (пойдёт в файл, но не в консоль)")
root_logger5.error("Корневой error (пойдёт и в консоль, и в файл)")
data_logger = logging.getLogger("data_loader")
data_logger.debug("data_loader debug (только в файл)")
data_logger.info("data_loader info (только в файл)")
data_logger.error("data_loader error (только в файл)")