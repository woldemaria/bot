"""
Middleware for handling rate limiting and other cross-cutting concerns
"""

import logging
import asyncio
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Callable, Any

from telegram import Update
from telegram.ext import ContextTypes

from config import RATE_LIMIT_ENABLED, RATE_LIMIT_CALLS, RATE_LIMIT_PERIOD

logger = logging.getLogger(__name__)


class RateLimitMiddleware:
    """Rate limiting middleware"""
    
    def __init__(self):
        self.user_requests: dict[int, list[datetime]] = defaultdict(list)
        self.rate_limit_enabled = RATE_LIMIT_ENABLED
        self.max_calls = RATE_LIMIT_CALLS
        self.time_period = RATE_LIMIT_PERIOD
    
    async def __call__(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
        """Check rate limits"""
        if not self.rate_limit_enabled:
            return True
        
        if not update.effective_user:
            return True
        
        user_id = update.effective_user.id
        now = datetime.now()
        
        # Clean old requests
        self.user_requests[user_id] = [
            req_time for req_time in self.user_requests[user_id]
            if now - req_time < timedelta(seconds=self.time_period)
        ]
        
        # Check if user exceeded rate limit
        if len(self.user_requests[user_id]) >= self.max_calls:
            logger.warning(f"Rate limit exceeded for user {user_id}")
            if update.effective_message:
                try:
                    await update.effective_message.reply_text(
                        "⏱️ You're sending messages too quickly. Please slow down.",
                        quote=False
                    )
                except Exception as e:
                    logger.error(f"Failed to send rate limit message: {e}")
            return False
        
        # Add current request
        self.user_requests[user_id].append(now)
        return True


class UserContextManager:
    """Manage user context and session data"""
    
    def __init__(self):
        self.user_sessions: dict[int, dict] = defaultdict(dict)
    
    def get_user_context(self, user_id: int) -> dict:
        """Get user context"""
        return self.user_sessions[user_id]
    
    def set_user_context(self, user_id: int, key: str, value: Any) -> None:
        """Set user context value"""
        self.user_sessions[user_id][key] = value
    
    def clear_user_context(self, user_id: int) -> None:
        """Clear user context"""
        self.user_sessions[user_id].clear()
    
    def remove_user_context_value(self, user_id: int, key: str) -> None:
        """Remove specific context value"""
        self.user_sessions[user_id].pop(key, None)


# Global context manager
context_manager = UserContextManager()
