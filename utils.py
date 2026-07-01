"""
Utility functions for the bot
"""

import asyncio
import logging
from typing import Optional, Dict, Any
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class PaginationHelper:
    """Helper class for paginating large result sets"""
    
    def __init__(self, items: list, page_size: int = 10):
        self.items = items
        self.page_size = page_size
        self.total_pages = (len(items) + page_size - 1) // page_size
    
    def get_page(self, page_num: int) -> tuple[list, int]:
        """Get specific page of items"""
        if page_num < 1 or page_num > self.total_pages:
            return [], 0
        
        start = (page_num - 1) * self.page_size
        end = start + self.page_size
        return self.items[start:end], page_num
    
    def get_pagination_info(self, page_num: int) -> str:
        """Get pagination info string"""
        if self.total_pages == 0:
            return "No items"
        return f"Page {page_num}/{self.total_pages}"


class TimeHelper:
    """Helper class for time-related operations"""
    
    @staticmethod
    def format_time(dt: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
        """Format datetime to string"""
        return dt.strftime(format_str)
    
    @staticmethod
    def get_time_ago(dt: datetime) -> str:
        """Get human-readable time ago string"""
        now = datetime.utcnow()
        diff = now - dt
        
        if diff.seconds < 60:
            return f"{diff.seconds}s ago"
        elif diff.seconds < 3600:
            return f"{diff.seconds // 60}m ago"
        elif diff.days == 0:
            return f"{diff.seconds // 3600}h ago"
        elif diff.days == 1:
            return "1 day ago"
        else:
            return f"{diff.days}d ago"
    
    @staticmethod
    def is_within_hours(dt: datetime, hours: int) -> bool:
        """Check if datetime is within specified hours"""
        return datetime.utcnow() - dt < timedelta(hours=hours)


class TextHelper:
    """Helper class for text formatting"""
    
    @staticmethod
    def truncate(text: str, max_length: int = 100) -> str:
        """Truncate text to max length"""
        if len(text) <= max_length:
            return text
        return text[:max_length - 3] + "..."
    
    @staticmethod
    def escape_html(text: str) -> str:
        """Escape HTML special characters"""
        return text.replace("&", "&amp;") \
                   .replace("<", "&lt;") \
                   .replace(">", "&gt;") \
                   .replace('"', "&quot;") \
                   .replace("'", "&#39;")
    
    @staticmethod
    def bold(text: str) -> str:
        """Make text bold in HTML"""
        return f"<b>{text}</b>"
    
    @staticmethod
    def code(text: str) -> str:
        """Format text as code in HTML"""
        return f"<code>{text}</code>"
    
    @staticmethod
    def italic(text: str) -> str:
        """Make text italic in HTML"""
        return f"<i>{text}</i>"


class UserHelper:
    """Helper class for user-related operations"""
    
    @staticmethod
    def get_user_mention(user_id: int, username: str = None) -> str:
        """Get user mention string"""
        if username:
            return f"@{username}"
        return f"<code>user_{user_id}</code>"
    
    @staticmethod
    def get_user_display_name(first_name: str, last_name: str = None) -> str:
        """Get user display name"""
        if last_name:
            return f"{first_name} {last_name}"
        return first_name or "User"


class ErrorHelper:
    """Helper class for error handling"""
    
    @staticmethod
    def get_error_message(error: Exception) -> str:
        """Get user-friendly error message"""
        error_type = type(error).__name__
        
        if "timeout" in str(error).lower():
            return "The request timed out. Please try again."
        elif "connection" in str(error).lower():
            return "Connection error. Please check your internet."
        else:
            return "An error occurred. Please try again later."
    
    @staticmethod
    def log_error(error: Exception, context: str = "") -> None:
        """Log error with context"""
        logger.error(f"Error {context}: {error}", exc_info=True)


class CacheHelper:
    """Simple in-memory cache with TTL"""
    
    def __init__(self):
        self.cache: Dict[str, tuple[Any, datetime]] = {}
    
    def set(self, key: str, value: Any, ttl_seconds: int = 300) -> None:
        """Set cache value with TTL"""
        expiry = datetime.utcnow() + timedelta(seconds=ttl_seconds)
        self.cache[key] = (value, expiry)
    
    def get(self, key: str) -> Optional[Any]:
        """Get cache value if not expired"""
        if key not in self.cache:
            return None
        
        value, expiry = self.cache[key]
        if datetime.utcnow() > expiry:
            del self.cache[key]
            return None
        
        return value
    
    def delete(self, key: str) -> None:
        """Delete cache value"""
        self.cache.pop(key, None)
    
    def clear(self) -> None:
        """Clear all cache"""
        self.cache.clear()


# Global cache instance
global_cache = CacheHelper()
