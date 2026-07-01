"""
Callback query handlers for inline button interactions
"""

import logging
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ContextTypes
from telegram.error import TelegramError, BadRequest

from database import get_user_stats, get_db, User, UserStats
from config import ENABLE_ADMIN_COMMANDS, ADMIN_USER_IDS

logger = logging.getLogger(__name__)


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle inline button callbacks"""
    query = update.callback_query
    user = query.from_user
    
    logger.info(f"Button callback from {user.id}: {query.data}")
    
    # Acknowledge the callback query
    await query.answer()
    
    # Route to appropriate handler
    data = query.data
    
    if data.startswith("stats_"):
        await handle_stats_callback(query, context, data)
    elif data.startswith("settings_"):
        await handle_settings_callback(query, context, data)
    elif data.startswith("admin_"):
        await handle_admin_callback(query, context, data, user.id)
    elif data.startswith("back_"):
        await handle_back_callback(query, context, data)


async def handle_stats_callback(query, context: ContextTypes.DEFAULT_TYPE, data: str) -> None:
    """Handle stats-related callbacks"""
    user_id = query.from_user.id
    
    if data == "stats_main":
        try:
            stats = get_user_stats(user_id)
            
            stats_text = f"""
<b>📊 Your Statistics:</b>

👤 User ID: <code>{user_id}</code>

<b>📈 Activity:</b>
💬 Messages: {stats.messages_sent}
⚙️ Commands: {stats.commands_used}
🖼️ Media: {stats.media_sent}
📍 Total: {stats.total_interactions}

🕐 Updated: {stats.updated_at.strftime('%Y-%m-%d %H:%M:%S')}
            """
            
            keyboard = [
                [InlineKeyboardButton("🔄 Refresh", callback_data="stats_main")],
                [InlineKeyboardButton("← Back", callback_data="back_main")],
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                stats_text.strip(),
                reply_markup=reply_markup,
                parse_mode='HTML'
            )
        except BadRequest as e:
            if "Message is not modified" in str(e):
                pass  # Ignore refresh with no changes
            else:
                raise
        except Exception as e:
            logger.error(f"Error in stats callback: {e}")
            await query.edit_message_text(
                "❌ Error loading statistics.",
                parse_mode='HTML'
            )


async def handle_settings_callback(query, context: ContextTypes.DEFAULT_TYPE, data: str) -> None:
    """Handle settings-related callbacks"""
    user_id = query.from_user.id
    
    if data == "settings_main":
        text = """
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
    
    elif data == "settings_notifications":
        text = """
<b>🔔 Notification Settings:</b>

Configure how you receive notifications from the bot.
        """
        keyboard = [
            [InlineKeyboardButton("✅ Enable All", callback_data="settings_notifications_on")],
            [InlineKeyboardButton("❌ Disable All", callback_data="settings_notifications_off")],
            [InlineKeyboardButton("← Back", callback_data="settings_main")],
        ]
    
    elif data == "settings_privacy":
        text = """
<b>🔒 Privacy Settings:</b>

Control your privacy preferences and data sharing.
        """
        keyboard = [
            [InlineKeyboardButton("🔐 Strict", callback_data="settings_privacy_strict")],
            [InlineKeyboardButton("⚖️ Balanced", callback_data="settings_privacy_balanced")],
            [InlineKeyboardButton("🔓 Open", callback_data="settings_privacy_open")],
            [InlineKeyboardButton("← Back", callback_data="settings_main")],
        ]
    
    elif data == "settings_language":
        text = """
<b>🌐 Language Settings:</b>

Choose your preferred language.
        """
        keyboard = [
            [InlineKeyboardButton("🇺🇸 English", callback_data="settings_language_en")],
            [InlineKeyboardButton("🇪🇸 Español", callback_data="settings_language_es")],
            [InlineKeyboardButton("🇫🇷 Français", callback_data="settings_language_fr")],
            [InlineKeyboardButton("← Back", callback_data="settings_main")],
        ]
    
    elif data == "settings_reset":
        text = """
<b>🔄 Reset Data:</b>

Are you sure? This action cannot be undone.
        """
        keyboard = [
            [InlineKeyboardButton("✅ Yes, Reset", callback_data="settings_reset_confirm")],
            [InlineKeyboardButton("❌ Cancel", callback_data="settings_main")],
        ]
    
    else:
        text = "<b>⚙️ Settings</b>\n\nOption not recognized."
        keyboard = [[InlineKeyboardButton("← Back", callback_data="settings_main")]]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await query.edit_message_text(
            text.strip(),
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
    except BadRequest as e:
        if "Message is not modified" not in str(e):
            logger.error(f"Error in settings callback: {e}")
    except Exception as e:
        logger.error(f"Error in settings callback: {e}")


async def handle_admin_callback(query, context: ContextTypes.DEFAULT_TYPE, data: str, user_id: int) -> None:
    """Handle admin callbacks - admin only"""
    
    # Check admin permissions
    if not ENABLE_ADMIN_COMMANDS or user_id not in ADMIN_USER_IDS:
        await query.answer("❌ Access denied", show_alert=True)
        return
    
    if data == "admin_system_stats":
        try:
            db = get_db()
            total_users = db.query(User).count()
            total_stats_records = db.query(UserStats).count()
            db.close()
            
            text = f"""
<b>🛠️ System Statistics:</b>

👥 Total Users: {total_users}
📊 Stats Records: {total_stats_records}

Database is operational ✓
            """
        except Exception as e:
            logger.error(f"Error getting system stats: {e}")
            text = "❌ Error loading system statistics."
        
        keyboard = [
            [InlineKeyboardButton("🔄 Refresh", callback_data="admin_system_stats")],
            [InlineKeyboardButton("← Back", callback_data="back_admin")],
        ]
    
    elif data == "admin_user_stats":
        text = """
<b>📈 User Statistics:</b>

Advanced user analytics and metrics can be configured here.
        """
        keyboard = [
            [InlineKeyboardButton("👥 Active Users", callback_data="admin_active_users")],
            [InlineKeyboardButton("💬 Messages", callback_data="admin_messages_stats")],
            [InlineKeyboardButton("← Back", callback_data="back_admin")],
        ]
    
    else:
        text = "<b>🛠️ Admin</b>\n\nOption not recognized."
        keyboard = [[InlineKeyboardButton("← Back", callback_data="back_admin")]]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await query.edit_message_text(
            text.strip(),
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
    except BadRequest as e:
        if "Message is not modified" not in str(e):
            logger.error(f"Error in admin callback: {e}")
    except Exception as e:
        logger.error(f"Error in admin callback: {e}")


async def handle_back_callback(query, context: ContextTypes.DEFAULT_TYPE, data: str) -> None:
    """Handle back button navigation"""
    
    if data == "back_main":
        text = """
<b>🤖 Main Menu</b>

Choose an option:
        """
        keyboard = [
            [InlineKeyboardButton("📊 Stats", callback_data="stats_main")],
            [InlineKeyboardButton("⚙️ Settings", callback_data="settings_main")],
            [InlineKeyboardButton("❓ Help", callback_data="help_main")],
        ]
    
    elif data == "back_admin":
        text = """
<b>🛠️ Admin Menu</b>

Choose an admin action:
        """
        keyboard = [
            [InlineKeyboardButton("📊 System Stats", callback_data="admin_system_stats")],
            [InlineKeyboardButton("📈 User Stats", callback_data="admin_user_stats")],
            [InlineKeyboardButton("← Main", callback_data="back_main")],
        ]
    
    else:
        text = "<b>Menu</b>"
        keyboard = [[InlineKeyboardButton("← Back", callback_data="back_main")]]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await query.edit_message_text(
            text.strip(),
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
    except BadRequest as e:
        if "Message is not modified" not in str(e):
            logger.error(f"Error in back callback: {e}")
    except Exception as e:
        logger.error(f"Error in back callback: {e}")
