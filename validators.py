"""
Data validators and input sanitization
"""

import re
import logging
from typing import Optional, Any

logger = logging.getLogger(__name__)


class Validator:
    """Input validation utilities"""
    
    @staticmethod
    def is_valid_username(username: str) -> bool:
        """Validate Telegram username format"""
        if not username or len(username) < 5 or len(username) > 32:
            return False
        return re.match(r"^[a-zA-Z0-9_]*$", username) is not None
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Validate URL format"""
        pattern = r'^https?://[^\s/$.?#].[^\s]*$'
        return re.match(pattern, url, re.IGNORECASE) is not None
    
    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """Validate phone number format"""
        # Basic phone validation - adjust as needed
        pattern = r'^\+?1?\d{9,15}$'
        return re.match(pattern, phone.replace(' ', '').replace('-', '')) is not None
    
    @staticmethod
    def sanitize_text(text: str, max_length: int = 4096) -> str:
        """Sanitize and truncate user text"""
        if not text:
            return ""
        
        # Remove null bytes
        text = text.replace('\x00', '')
        
        # Truncate
        if len(text) > max_length:
            text = text[:max_length]
        
        return text
    
    @staticmethod
    def is_safe_filename(filename: str) -> bool:
        """Check if filename is safe for storage"""
        # Disallow path traversal and special characters
        dangerous_patterns = ['..', '/', '\\', ':', '*', '?', '"', '<', '>', '|']
        return not any(pattern in filename for pattern in dangerous_patterns)
    
    @staticmethod
    def validate_user_id(user_id: Any) -> bool:
        """Validate user ID is a valid integer"""
        try:
            uid = int(user_id)
            return uid > 0
        except (ValueError, TypeError):
            return False


class Sanitizer:
    """Input sanitization utilities"""
    
    @staticmethod
    def sanitize_sql_string(value: str) -> str:
        """Basic SQL injection prevention (use parameterized queries instead)"""
        # Replace dangerous characters
        return value.replace("'", "''").replace('"', '""')
    
    @staticmethod
    def sanitize_html(html: str) -> str:
        """Remove HTML special characters"""
        replacements = {
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#39;',
        }
        for char, replacement in replacements.items():
            html = html.replace(char, replacement)
        return html
    
    @staticmethod
    def sanitize_command(command: str) -> str:
        """Extract and sanitize command name"""
        if not command:
            return ""
        
        # Remove @ if present
        command = command.lstrip('@/')
        
        # Keep only alphanumeric and underscore
        command = re.sub(r'[^a-zA-Z0-9_]', '', command)
        
        return command.lower()
    
    @staticmethod
    def sanitize_message(message: str) -> str:
        """Sanitize message for logging and display"""
        # Remove null bytes
        message = message.replace('\x00', '')
        
        # Replace multiple spaces
        message = re.sub(r'\s+', ' ', message)
        
        # Trim
        message = message.strip()
        
        return message
    
    @staticmethod
    def sanitize_callback_data(data: str) -> str:
        """Validate callback data format"""
        # Callback data should be alphanumeric, underscore, and hyphen
        if not data or len(data) > 64:
            return ""
        
        valid_chars = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-')
        if not all(c in valid_chars for c in data):
            return ""
        
        return data


class TypeValidator:
    """Type validation utilities"""
    
    @staticmethod
    def validate_int(value: Any, min_val: int = None, max_val: int = None) -> Optional[int]:
        """Validate integer value"""
        try:
            val = int(value)
            if min_val is not None and val < min_val:
                return None
            if max_val is not None and val > max_val:
                return None
            return val
        except (ValueError, TypeError):
            return None
    
    @staticmethod
    def validate_float(value: Any, min_val: float = None, max_val: float = None) -> Optional[float]:
        """Validate float value"""
        try:
            val = float(value)
            if min_val is not None and val < min_val:
                return None
            if max_val is not None and val > max_val:
                return None
            return val
        except (ValueError, TypeError):
            return None
    
    @staticmethod
    def validate_bool(value: Any) -> bool:
        """Convert value to boolean"""
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ['true', 'yes', '1', 'on']
        return bool(value)
