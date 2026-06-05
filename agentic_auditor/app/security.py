import re
from cryptography.fernet import Fernet
import json
import hashlib
from typing import Any, List, Dict

# Pre-compiled regex patterns for anomaly detection
XSS_PATTERNS = [
    re.compile(r'<script\b', re.IGNORECASE),
    re.compile(r'javascript:', re.IGNORECASE),
    re.compile(r'on\w+\s*=', re.IGNORECASE),
    re.compile(r'alert\s*\(', re.IGNORECASE),
    re.compile(r'eval\s*\(', re.IGNORECASE),
    re.compile(r'iframe', re.IGNORECASE),
    re.compile(r'onerror', re.IGNORECASE),
    re.compile(r'onclick', re.IGNORECASE)
]

SQL_INJECTION_PATTERNS = [
    re.compile(r'(?i)union.*select'),
    re.compile(r'(?i)insert.*into'),
    re.compile(r'(?i)drop.*table'),
    re.compile(r'(?i)or.*1=1'),
    re.compile(r'(?i)--.*$'),
    re.compile(r'(?i);.*--'),
    re.compile(r'(?i)/\*(.|\n)*?\*/')
]

class SecurityManager:
    def __init__(self, key: bytes = None):
        if key is None:
            self.key = Fernet.generate_key()
        else:
            self.key = key
        self.cipher_suite = Fernet(self.key)

    def encrypt_data(self, data: Any) -> bytes:
        json_data = json.dumps(data).encode()
        return self.cipher_suite.encrypt(json_data)

    def decrypt_data(self, encrypted_data: bytes) -> Any:
        decrypted_json = self.cipher_suite.decrypt(encrypted_data).decode()
        return json.loads(decrypted_json)

    def sign_event(self, event_data: Dict[str, Any]) -> str:
        """Create a tamper-resistant signature for an audit event"""
        event_str = json.dumps(event_data, sort_keys=True)
        return hashlib.sha256((event_str + self.key.decode()).encode()).hexdigest()

    def scan_for_anomalies(self, text: str) -> List[str]:
        """Scan text for potential XSS or SQLi attempts"""
        anomalies = []
        for pattern in XSS_PATTERNS:
            if pattern.search(text):
                anomalies.append(f"Potential XSS detected: {pattern.pattern}")
        
        for pattern in SQL_INJECTION_PATTERNS:
            if pattern.search(text):
                anomalies.append(f"Potential SQLi detected: {pattern.pattern}")
                
        return anomalies

import os

# Global instance for easy access
# We load the key from an environment variable. 
# If not found, we generate a transient one (NOT recommended for production persistence).
_env_key = os.getenv("AGENTIC_SECURITY_KEY")
security_manager = SecurityManager(key=_env_key.encode() if _env_key else None)

