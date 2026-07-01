"""
Main Telegram Bot Application
Implements Bot API functionality with proper error handling, logging, and database support
"""

import logging
from telegram import Update, BotCommand
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, \
    ContextTypes, filters
from telegram.error import TelegramError

from config import BOT_TOKEN, POLLING_INTERVAL, POLLING_TIMEOUT, LOG_LEVEL, LOG_FILE
from handlers import command_handlers, message_handlers, callback_handlers
from database import init_db
from logging_config import setup_logging

# Configure logging
logger = logging.getLogger(__name__)
setup_logging(LOG_LEVEL, LOG_FILE)


async def post_init(application: Application) -> None:
    """Initialize bot after it's ready"""
    logger.info("Bot initialized successfully")
    await init_db()
    
    # Set bot commands
    commands = [
        BotCommand("start", "Start the bot"),
        BotCommand("help", "Get help information"),
        BotCommand("stats", "View your statistics"),
        BotCommand("settings", "Configure your preferences"),
        BotCommand("admin", "Admin commands (admin only)"),
    ]
    
    try:
        await application.bot.set_my_commands(commands)
        logger.info("Bot commands set successfully")
    except TelegramError as e:
        logger.error(f"Failed to set bot commands: {e}")


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle errors in the bot"""
    logger.error(f"Update {update} caused error: {context.error}")
    
    if update and update.effective_message:
        try:
            await update.effective_message.reply_text(
                "❌ An error occurred. Please try again or contact support.",
                quote=False
            )
        except TelegramError as e:
            logger.error(f"Failed to send error message: {e}")


def setup_handlers(application: Application) -> None:
    """Setup all command and message handlers"""
    
    # Command Handlers
    application.add_handler(CommandHandler("start", command_handlers.start_command))
    application.add_handler(CommandHandler("help", command_handlers.help_command))
    application.add_handler(CommandHandler("stats", command_handlers.stats_command))
    application.add_handler(CommandHandler("settings", command_handlers.settings_command))
    application.add_handler(CommandHandler("admin", command_handlers.admin_command))
    
    # Callback Query Handlers (for inline button responses)
    application.add_handler(CallbackQueryHandler(
        callback_handlers.button_callback,
        pattern="^(settings|stats|admin|back)_.*"
    ))
    
    # Message Handlers
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        message_handlers.handle_text_message
    ))
    
    application.add_handler(MessageHandler(
        filters.PHOTO | filters.Document.ALL,
        message_handlers.handle_media
    ))
    
    # Error handler
    application.add_error_handler(error_handler)
    
    logger.info("All handlers registered successfully")


def main() -> None:
    """Start the bot"""
    logger.info("Starting Telegram Bot...")
    
    # Create application
    application = Application.builder() \
        .token(BOT_TOKEN) \
        .post_init(post_init) \
        .build()
    
    # Setup handlers
    setup_handlers(application)

    logger.info("Starting polling...")
    
    try:
        # Start the bot with polling
        application.run_polling(
            poll_interval=POLLING_INTERVAL,
            timeout=POLLING_TIMEOUT,
            allowed_updates=Update.ALL_TYPES,
            drop_pending_updates=False
        )
    except KeyboardInterrupt:
        logger.info("Bot interrupted by user")
    except Exception as e:
        logger.critical(f"Fatal error in bot: {e}", exc_info=True)
        raise


if __name__ == '__main__':
    main()
