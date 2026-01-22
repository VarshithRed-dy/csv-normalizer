from loguru import logger
import os

os.makedirs("logs", exist_ok=True)

logger.add(
    "logs/app.log",
    rotation="1 MB",
    format="{time} | {level} | {message}",
    level="INFO"
)
logger.info("Logger initialized and ready to use.")