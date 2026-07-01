"""
Configuration module for Telegram Bot
Handles environment variables and configuration settings
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project root
PROJECT_ROOT = Path(__file__).parent

# Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN', '')
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set")

# Polling Configuration
POLLING_INTERVAL = int(os.getenv('POLLING_INTERVAL', '1'))
POLLING_TIMEOUT = int(os.getenv('POLLING_TIMEOUT', '30'))

# Webhook Configuration (optional)
WEBHOOK_URL = os.getenv('WEBHOOK_URL', '')
WEBHOOK_PORT = int(os.getenv('WEBHOOK_PORT', '8443'))
WEBHOOK_LISTEN = os.getenv('WEBHOOK_LISTEN', '0.0.0.0')

# Database Configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///telegram_bot.db')
DB_ECHO = os.getenv('DB_ECHO', 'False').lower() == 'true'

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
LOG_FILE = PROJECT_ROOT / 'logs' / 'bot.log'

# Feature Flags
ENABLE_ADMIN_COMMANDS = os.getenv('ENABLE_ADMIN_COMMANDS', 'True').lower() == 'true'
ENABLE_USER_STATS = os.getenv('ENABLE_USER_STATS', 'True').lower() == 'true'
ENABLE_MESSAGE_LOGGING = os.getenv('ENABLE_MESSAGE_LOGGING', 'True').lower() == 'true'

# Admin Users (comma-separated user IDs)
ADMIN_USER_IDS = list(map(int, os.getenv('ADMIN_USER_IDS', '').split(','))) \
    if os.getenv('ADMIN_USER_IDS') else []

# Rate Limiting
RATE_LIMIT_ENABLED = os.getenv('RATE_LIMIT_ENABLED', 'True').lower() == 'true'
RATE_LIMIT_CALLS = int(os.getenv('RATE_LIMIT_CALLS', '10'))
RATE_LIMIT_PERIOD = int(os.getenv('RATE_LIMIT_PERIOD', '60'))

# Timeout for user interactions (seconds)
USER_INTERACTION_TIMEOUT = int(os.getenv('USER_INTERACTION_TIMEOUT', '300'))

# Create logs directory if it doesn't exist
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

# Ensure database directory exists
db_path = DATABASE_URL.replace('sqlite:///', '')
Path(db_path).parent.mkdir(parents=True, exist_ok=True)
