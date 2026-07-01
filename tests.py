#!/usr/bin/env python3
"""
Test suite for Telegram Bot functionality
Run tests to verify bot components work correctly
"""

import logging
from datetime import datetime

from config import BOT_TOKEN, DATABASE_URL
from database import init_db, get_or_create_user, get_user_stats, update_user_stats
from utils import TimeHelper, TextHelper, PaginationHelper
from validators import Validator, Sanitizer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_config():
    """Test configuration"""
    logger.info("Testing configuration...")
    
    assert BOT_TOKEN, "BOT_TOKEN not set"
    assert DATABASE_URL, "DATABASE_URL not set"
    assert BOT_TOKEN != "your_bot_token_here", "BOT_TOKEN is still example value"
    
    logger.info("✓ Configuration test passed")


async def test_database():
    """Test database functionality"""
    logger.info("Testing database...")
    
    await init_db()
    
    # Test user creation
    user = get_or_create_user(
        user_id=123456789,
        username="testuser",
        first_name="Test",
        last_name="User"
    )
    assert user, "Failed to create user"
    assert user.user_id == 123456789, "User ID mismatch"
    
    # Test stats
    stats = get_user_stats(123456789)
    assert stats, "Failed to get stats"
    
    # Test stats update
    update_user_stats(123456789, 'text')
    update_user_stats(123456789, 'command')
    
    updated_stats = get_user_stats(123456789)
    assert updated_stats.total_interactions > 0, "Stats not updated"
    
    logger.info("✓ Database test passed")


def test_validators():
    """Test validator functions"""
    logger.info("Testing validators...")
    
    # Username validation
    assert Validator.is_valid_username("valid_user"), "Valid username rejected"
    assert not Validator.is_valid_username("ab"), "Invalid username accepted"
    
    # Email validation
    assert Validator.is_valid_email("test@example.com"), "Valid email rejected"
    assert not Validator.is_valid_email("invalid@"), "Invalid email accepted"
    
    # URL validation
    assert Validator.is_valid_url("https://example.com"), "Valid URL rejected"
    assert not Validator.is_valid_url("not a url"), "Invalid URL accepted"
    
    # Phone validation
    assert Validator.is_valid_phone("+1234567890"), "Valid phone rejected"
    assert not Validator.is_valid_phone("123"), "Invalid phone accepted"
    
    logger.info("✓ Validator test passed")


def test_sanitizers():
    """Test sanitizer functions"""
    logger.info("Testing sanitizers...")
    
    # HTML sanitization
    sanitized = Sanitizer.sanitize_html("<script>alert('xss')</script>")
    assert "<" not in sanitized, "HTML not sanitized"
    
    # Command sanitization
    command = Sanitizer.sanitize_command("@/TESTCMD!")
    assert command == "testcmd", "Command not properly sanitized"
    
    # Message sanitization
    message = Sanitizer.sanitize_message("  hello   world  ")
    assert message == "hello world", "Message not properly sanitized"
    
    logger.info("✓ Sanitizer test passed")


def test_utils():
    """Test utility functions"""
    logger.info("Testing utilities...")
    
    # Time helper
    now = datetime.utcnow()
    time_ago = TimeHelper.get_time_ago(now)
    assert "ago" in time_ago or "0s ago" == time_ago, "Time ago formatting failed"
    
    # Text helper
    truncated = TextHelper.truncate("A" * 200, 50)
    assert len(truncated) <= 50, "Text truncation failed"
    
    # Pagination helper
    items = list(range(100))
    paginator = PaginationHelper(items, page_size=10)
    assert paginator.total_pages == 10, "Pagination calculation failed"
    
    page, page_num = paginator.get_page(1)
    assert len(page) == 10, "Pagination retrieval failed"
    
    logger.info("✓ Utils test passed")


def run_all_tests():
    """Run all tests"""
    import asyncio
    
    logger.info("=" * 50)
    logger.info("Running Telegram Bot Test Suite")
    logger.info("=" * 50)
    
    try:
        test_config()
        asyncio.run(test_database())
        test_validators()
        test_sanitizers()
        test_utils()
        
        logger.info("=" * 50)
        logger.info("✅ All tests passed!")
        logger.info("=" * 50)
        return True
        
    except AssertionError as e:
        logger.error(f"❌ Test failed: {e}")
        return False
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}", exc_info=True)
        return False


if __name__ == "__main__":
    import sys
    success = run_all_tests()
    sys.exit(0 if success else 1)
