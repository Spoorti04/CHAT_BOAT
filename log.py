import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="chatbot.log",
    level=logging.INFO,
    format="%(asctime)s[%(levelname)s]%(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
# Use the loger insted of print()
logging.info("The script has started successfully")
user_status="premium"
logging.info(f"User status detected:{user_status}")
#Simulating an error
try:
    result=10/0
except ZeroDivisionError as e:
    logging.error(f"A math error occoured:{e}")
logging.info("Script finished.")



