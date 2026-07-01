"""
Command handlers for bot commands (/start, /help, etc.)
"""

import logging
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ContextTypes
from telegram.error import TelegramError

from database import get_or_create_user, get_user_stats, update_user_stats
from config import ENABLE_ADMIN_COMMANDS, ADMIN_USER_IDS

logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /start command"""
    user = update.effective_user
    chat = update.effective_chat
    
    # Save user to database
    db_user = get_or_create_user(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )
    
    # Update stats
    update_user_stats(user.id, 'command')
    
    logger.info(f"User {user.id} ({user.username}) started the bot")
    
    # Build welcome message
    welcome_text = f"""
👋 Welcome to Telegram Bot, {user.first_name}!

I'm a feature-rich Telegram bot built with the official Bot API.

Use /help to see available commands.
    """
    
    # Create inline keyboard
    keyboard = [
        [InlineKeyboardButton("📊 View Stats", callback_data="stats_main")],
        [InlineKeyboardButton("⚙️ Settings", callback_data="settings_main")],
        [InlineKeyboardButton("❓ Help", callback_data="help_main")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await update.message.reply_text(
            welcome_text.strip(),
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
    except TelegramError as e:
        logger.error(f"Failed to send start message: {e}")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /help command"""
    user = update.effective_user
    update_user_stats(user.id, 'command')
    
    help_text = """
<b>📖 Available Commands:</b>

<b>/start</b> - Start the bot
<b>/help</b> - Show this help message
<b>/stats</b> - View your statistics
<b>/settings</b> - Configure your preferences
<b>/admin</b> - Admin commands (admin only)

<b>🔹 Features:</b>
• Message handling with logging
• User statistics tracking
• Rate limiting protection
• Interactive inline buttons
• Media support (photos, documents)
• Command management

<b>💡 Tips:</b>
• Use inline buttons for interactive features
• Commands are case-insensitive
• Your data is safely stored
• Report issues with /admin command

Need more help? Use the inline buttons or try each command!
    """
    
    try:
        await update.message.reply_text(
            help_text.strip(),
            parse_mode='HTML'
        )
    except TelegramError as e:
        logger.error(f"Failed to send help message: {e}")


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /stats command"""
    user = update.effective_user
    update_user_stats(user.id, 'command')
    
    try:
        stats = get_user_stats(user.id)
        
        stats_text = f"""
<b>📊 Your Statistics:</b>

👤 User ID: <code>{user.id}</code>
📱 Username: @{user.username or 'N/A'}
👤 Name: {user.first_name} {user.last_name or ''}

<b>📈 Activity:</b>
💬 Messages Sent: {stats.messages_sent}
⚙️ Commands Used: {stats.commands_used}
🖼️ Media Sent: {stats.media_sent}
📍 Total Interactions: {stats.total_interactions}

🕐 Updated: {stats.updated_at.strftime('%Y-%m-%d %H:%M:%S')}
        """
        
        await update.message.reply_text(
            stats_text.strip(),
            parse_mode='HTML'
        )
    except Exception as e:
        logger.error(f"Error fetching stats for user {user.id}: {e}")
        await update.message.reply_text(
            "❌ Error loading your statistics.",
            quote=False
        )


async def settings_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /settings command"""
    user = update.effective_user
    update_user_stats(user.id, 'command')
    
    settings_text = """
<b>⚙️ Settings:</b>

Choose an option to configure your preferences:
    """
    
    keyboard = [
        [InlineKeyboardButton("🔔 Notifications", callback_data="settings_notifications")],
        [InlineKeyboardButton("🔒 Privacy", callback_data="settings_privacy")],
        [InlineKeyboardButton("🌐 Language", callback_data="settings_language")],
        [InlineKeyboardButton("🔄 Reset Data", callback_data="settings_reset")],
        [InlineKeyboardButton("← Back", callback_data="back_main")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await update.message.reply_text(
            settings_text.strip(),
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
    except TelegramError as e:
        logger.error(f"Failed to send settings message: {e}")


async def admin_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /admin command - admin only"""
    user = update.effective_user
    update_user_stats(user.id, 'command')
    
    # Check if user is admin
    if not ENABLE_ADMIN_COMMANDS or user.id not in ADMIN_USER_IDS:
        logger.warning(f"Unauthorized admin command attempt by user {user.id}")
        await update.message.reply_text(
            "❌ You don't have permission to use this command.",
            quote=False
        )
        return
    
    admin_text = """
<b>🛠️ Admin Commands:</b>

Choose an admin action:
    """
    
    keyboard = [
        [InlineKeyboardButton("📊 System Stats", callback_data="admin_system_stats")],
        [InlineKeyboardButton("📈 User Stats", callback_data="admin_user_stats")],
        [InlineKeyboardButton("🔍 Logs", callback_data="admin_logs")],
        [InlineKeyboardButton("🔧 Maintenance", callback_data="admin_maintenance")],
        [InlineKeyboardButton("← Back", callback_data="back_main")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await update.message.reply_text(
            admin_text.strip(),
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
    except TelegramError as e:
        logger.error(f"Failed to send admin message: {e}")
