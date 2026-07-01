# Telegram Bot - Production Ready Implementation

A professional-grade Telegram bot built with the official **Telegram Bot API**, featuring comprehensive error handling, database persistence, rate limiting, and advanced command management.

## 🎯 Features

### Core Features
- ✅ **Bot API Integration** - Official Telegram Bot API via python-telegram-bot
- ✅ **User Management** - Persistent user data storage with SQLAlchemy ORM
- ✅ **Command Handling** - /start, /help, /stats, /settings, /admin
- ✅ **Message Processing** - Text and media (photos, documents, videos, audio)
- ✅ **Inline Buttons** - Interactive callback-based UI navigation
- ✅ **Rate Limiting** - Built-in protection against spam and abuse
- ✅ **Statistics Tracking** - User activity metrics and analytics
- ✅ **Message Logging** - Comprehensive message and interaction logging
- ✅ **Error Handling** - Graceful error recovery and user feedback
- ✅ **Logging System** - Rotating file logs with console output

### Database Features
- User profiles (ID, username, first/last name)
- User statistics (messages, commands, media, interactions)
- Message logging (audit trail, type tracking)
- Chat management (groups, channels, private chats)
- Persistent session data

### Security Features
- Rate limiting (configurable calls per time period)
- Admin command authentication
- User data validation
- Error logging without exposing sensitive data
- Input sanitization

## 📋 Project Structure

```
telegramBot/
├── bot.py                 # Main application entry point
├── config.py              # Configuration management
├── database.py            # SQLAlchemy models and database operations
├── middleware.py          # Rate limiting and context management
├── logging_config.py      # Logging configuration
├── handlers/
│   ├── __init__.py
│   ├── command_handlers.py    # /start, /help, /stats, /settings, /admin
│   ├── message_handlers.py    # Text and media message processing
│   └── callback_handlers.py   # Inline button callbacks
├── requirements.txt       # Python dependencies
├── .env.example           # Environment configuration template
└── README.md              # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip (Python package manager)
- Telegram Bot Token (from @BotFather)

### Installation

1. **Clone or setup the project**
```bash
cd /home/woldemariam/Desktop/telegramBot
```

2. **Create a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env and add your BOT_TOKEN
nano .env
```

5. **Set your BOT_TOKEN**
```bash
# In .env file:
BOT_TOKEN=123456789:ABCdefGHIjklmNOPqrsTUVwxyz...
```

### Running the Bot

```bash
python bot.py
```

The bot will start polling for messages. You should see:
```
2024-01-15 10:30:45,123 - root - INFO - Starting Telegram Bot...
2024-01-15 10:30:45,234 - root - INFO - Database initialized successfully
2024-01-15 10:30:45,345 - root - INFO - All handlers registered successfully
2024-01-15 10:30:45,456 - root - INFO - Bot initialized successfully
2024-01-15 10:30:45,567 - root - INFO - Starting polling...
```

## 📱 Available Commands

### User Commands
- **/start** - Initialize bot and see welcome screen
- **/help** - Display all available commands
- **/stats** - View personal statistics
- **/settings** - Configure preferences
- **/admin** - Admin panel (admin only)

### Interactive Features
- **Inline Buttons** - Navigate menus with buttons
- **Message Echo** - Automatic message acknowledgment
- **Media Handling** - Process photos, documents, videos

## ⚙️ Configuration

Edit `.env` to customize:

```env
# Bot token (required)
BOT_TOKEN=your_token_here

# Polling settings
POLLING_INTERVAL=1          # Time between polls
POLLING_TIMEOUT=30          # Poll timeout in seconds

# Database
DATABASE_URL=sqlite:///telegram_bot.db    # SQLite (default) or PostgreSQL

# Logging
LOG_LEVEL=INFO              # INFO, DEBUG, WARNING, ERROR

# Features
ENABLE_ADMIN_COMMANDS=True
ENABLE_MESSAGE_LOGGING=True
ENABLE_USER_STATS=True

# Admin setup (comma-separated user IDs)
ADMIN_USER_IDS=123456,789012

# Rate limiting
RATE_LIMIT_ENABLED=True
RATE_LIMIT_CALLS=10
RATE_LIMIT_PERIOD=60        # Max 10 calls per 60 seconds
```

## 🗄️ Database Schema

### Users Table
- `user_id` - Unique Telegram user ID
- `username` - Telegram username
- `first_name`, `last_name` - User names
- `is_premium`, `is_blocked` - User status
- `created_at`, `updated_at`, `last_interaction` - Timestamps

### UserStats Table
- `user_id` - Reference to user
- `messages_sent` - Total text messages
- `commands_used` - Total commands executed
- `media_sent` - Total media files
- `total_interactions` - Overall interaction count

### MessageLogs Table
- Timestamp, user_id, chat_id
- Message type (text, photo, video, etc.)
- Message content (first 500 chars)

### Chats Table
- `chat_id` - Telegram chat ID
- `chat_type` - Type of chat (private, group, channel)
- `title`, `username` - Chat identification

## 📊 API Endpoints Reference

Based on Telegram Bot API v7.x:

### Message Methods
- `sendMessage()` - Send text messages
- `sendPhoto()`, `sendDocument()` - Send media
- `editMessageText()` - Edit existing messages
- `deleteMessage()` - Delete messages

### Command Management
- `setMyCommands()` - Register bot commands
- `getMyCommands()` - Retrieve command list

### User Data
- `getMe()` - Get bot information
- `getUserProfilePhotos()` - Get user profile pics

### Chat Management
- `getChat()` - Get chat information
- `getChatMembers()` - List chat participants

## 🔐 Security Considerations

1. **Environment Variables** - Store sensitive data in `.env`, never commit to git
2. **Admin Commands** - Protected by user ID whitelist
3. **Rate Limiting** - Prevent spam and abuse
4. **Input Validation** - Sanitize user input before logging
5. **Error Handling** - Don't expose internal details in user messages
6. **Database** - Use parameterized queries (handled by SQLAlchemy)

## 🛠️ Development

### Adding New Commands

1. Create handler in `handlers/command_handlers.py`:
```python
async def my_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    update_user_stats(user.id, 'command')
    await update.message.reply_text("Response text")
```

2. Register in `bot.py`:
```python
application.add_handler(CommandHandler("mycommand", command_handlers.my_command))
```

### Adding New Message Handlers

Edit `handlers/message_handlers.py` or create new specialized handlers and register them in `setup_handlers()`.

### Using the Database

```python
from database import get_or_create_user, get_user_stats, update_user_stats

# Get or create user
user = get_or_create_user(user_id, username, first_name, last_name)

# Get statistics
stats = get_user_stats(user_id)
print(stats.messages_sent)

# Update statistics
update_user_stats(user_id, 'text')
```

## 📚 Resources

- [Telegram Bot API Documentation](https://core.telegram.org/bots/api)
- [Bot API Features](https://core.telegram.org/bots/features)
- [python-telegram-bot Documentation](https://python-telegram-bot.readthedocs.io/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)

## 🐛 Troubleshooting

### Bot not responding
1. Check BOT_TOKEN in .env
2. Verify internet connection
3. Check logs: `tail -f logs/bot.log`

### Database errors
1. Ensure database file has write permissions
2. Check DATABASE_URL format
3. Delete .db file to recreate schema

### Rate limit issues
1. Adjust RATE_LIMIT_CALLS and RATE_LIMIT_PERIOD
2. Disable rate limiting if testing: `RATE_LIMIT_ENABLED=False`

## 📝 Logging

Logs are stored in `logs/bot.log` with rotation (10MB per file, 5 backups).

View recent logs:
```bash
tail -f logs/bot.log
```

## 🚢 Deployment

### Using systemd (Linux)

Create `/etc/systemd/system/telegram-bot.service`:
```ini
[Unit]
Description=Telegram Bot
After=network.target

[Service]
Type=simple
User=telegrambot
WorkingDirectory=/home/woldemariam/Desktop/telegramBot
ExecStart=/usr/bin/python3 /home/woldemariam/Desktop/telegramBot/bot.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
```

### Using Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "bot.py"]
```

Build and run:
```bash
docker build -t telegram-bot .
docker run -e BOT_TOKEN=your_token telegram-bot
```

## 📄 License

This implementation is provided as-is for educational and production use.

## 📧 Support

For issues or questions:
1. Check logs in `logs/bot.log`
2. Review [Telegram Bot API docs](https://core.telegram.org/bots/api)
3. Check [python-telegram-bot issues](https://github.com/python-telegram-bot/python-telegram-bot/issues)

---

Built with Python, SQLAlchemy, and Telegram Bot API
