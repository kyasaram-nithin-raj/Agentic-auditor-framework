import logging
from datetime import datetime, timezone
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("agentic-auditor")

def get_utc_now() -> datetime:
    """Get current UTC timestamp"""
    return datetime.now(timezone.utc)

def format_timestamp(dt: datetime) -> str:
    """Format datetime for consistent UI/Audit display"""
    return dt.isoformat()

def serialize_for_audit(data: dict) -> str:
    """Consistently serialize data for cryptographic signing"""
    return json.dumps(data, sort_keys=True)
