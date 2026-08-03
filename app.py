from src.MyProject.logger import logging
from src.MyProject.exceptions import CustomException
import sys


if __name__ == "__main__":
    logging.info("Logging started")


try:
   a = 1 / 0

except Exception as e:
       logging.info("Custom Exception occurred")
       raise CustomException(e, sys)        