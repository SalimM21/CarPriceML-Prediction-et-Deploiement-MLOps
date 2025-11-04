"""
Configuration du logging pour CarPriceML
- Logging standardisé pour l'API et les services ML
- Affichage console et possibilité d'ajouter un fichier
"""

import logging
import sys
from logging.handlers import RotatingFileHandler
from app.core.config import DEBUG

# Création d'un logger
logger = logging.getLogger("CarPriceML")
logger.setLevel(logging.DEBUG if DEBUG else logging.INFO)

# Formatage des messages
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Handler console
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.DEBUG if DEBUG else logging.INFO)
console_handler.setFormatter(formatter)

# Handler fichier avec rotation
file_handler = RotatingFileHandler("logs/carpriceml.log", maxBytes=5*1024*1024, backupCount=3)
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

# Ajout des handlers au logger
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# Exemple d'utilisation
if __name__ == "__main__":
    logger.debug("Debug : test du logger")
    logger.info("Info : logger configuré")
    logger.warning("Warning : exemple de message")
    logger.error("Error : message d'erreur exemple")
    logger.critical("Critical : message critique exemple")
