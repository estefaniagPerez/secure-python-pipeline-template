import logging
import sys

# In a real app, this would output JSON, but for now, a clean format works.
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)

logger = logging.getLogger("app_logger")

def process_data(data):
    """
    Simulates processing data securely.
    """
    if not data:
        logger.warning("Received empty data payload")
        return False
    
    logger.info(f"Processing payload size: {len(data)} bytes")
    return True

if __name__ == "__main__":
    logger.info("Application starting up...")
    result = process_data("sample_telemetry")
    logger.info(f"Processing result: {result}")