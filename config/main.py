import json
import logging
from dataclasses import dataclass
from typing import Optional, Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class Payment:
    amount: float
    currency: str
    customer_id: str
    payment_method: str
    metadata: Optional[Dict[str, Any]] = None

class PaymentProcessor:
    def __init__(self, config_path: str = "config.json"):
        self.config = self._load_config(config_path)

    def _load_config(self, config_path: str) -> Dict[str, Any]:
        try:
            with open(config_path, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            logger.error(f"Config file not found: {config_path}")
            raise
        except json.JSONDecodeError:
            logger.error(f"Invalid JSON in config file: {config_path}")
            raise

    def process_payment(self, payment: Payment) -> bool:
        try:
            logger.info(f"Processing payment of {payment.amount} {payment.currency} for customer {payment.customer_id}")
            
            # Simulate payment processing
            if payment.amount <= 0:
                raise ValueError("Payment amount must be positive")
            
            logger.info("Payment processed successfully")
            return True
        except Exception as e:
            logger.error(f"Payment processing failed: {str(e)}")
            return False

if __name__ == "__main__":
    try:
        processor = PaymentProcessor()
        sample_payment = Payment(
            amount=100.0,
            currency="USD",
            customer_id="cust_12345",
            payment_method="credit_card",
            metadata={"order_id": "ord_67890"}
        )
        success = processor.process_payment(sample_payment)
        logger.info(f"Payment success: {success}")
    except Exception as e:
        logger.error(f"Application error: {str(e)}")