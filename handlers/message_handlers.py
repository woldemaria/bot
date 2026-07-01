"""
Message handlers for processing user messages and media
"""

import logging
from telegram import Update
from telegram.ext import ContextTypes
from telegram.error import TelegramError

from database import get_or_create_user, update_user_stats, log_message
from config import ENABLE_MESSAGE_LOGGING

logger = logging.getLogger(__name__)


async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle text messages"""
    user = update.effective_user
    message = update.message
    chat = update.effective_chat
    
    # Save user
    get_or_create_user(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )
    
    # Update stats
    update_user_stats(user.id, 'text')
    
    # Log message if enabled
    if ENABLE_MESSAGE_LOGGING:
        log_message(
            user_id=user.id,
            chat_id=chat.id,
            message_id=message.message_id,
            message_text=message.text,
            message_type='text'
        )
    
    logger.info(f"Text message from {user.id}: {message.text[:50]}")
    
    # Echo message back
    try:
        response = f"""
✓ <b>Message Received</b>

👤 From: {user.first_name} {user.last_name or ''} (@{user.username or 'N/A'})
🆔 User ID: <code>{user.id}</code>

Your message: <code>{message.text}</code>
Message ID: <code>{message.message_id}</code>
Chat ID: <code>{chat.id}</code>

<i>This is a demo echo. Configure your bot logic in message_handlers.py</i>
        """
        
        await message.reply_text(
            response.strip(),
            parse_mode='HTML',
            quote=True
        )
    except TelegramError as e:
        logger.error(f"Failed to send message response: {e}")


async def handle_media(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle media files (photos, documents, etc.)"""
    user = update.effective_user
    message = update.message
    chat = update.effective_chat
    
    # Save user
    get_or_create_user(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )
    
    # Determine media type
    media_type = 'unknown'
    file_id = None
    file_size = None
    
    if message.photo:
        media_type = 'photo'
        file_id = message.photo[-1].file_id
        file_size = message.photo[-1].file_size
    elif message.document:
        media_type = 'document'
        file_id = message.document.file_id
        file_size = message.document.file_size
    elif message.video:
        media_type = 'video'
        file_id = message.video.file_id
        file_size = message.video.file_size
    elif message.audio:
        media_type = 'audio'
        file_id = message.audio.file_id
        file_size = message.audio.file_size
    
    # Update stats
    update_user_stats(user.id, media_type)
    
    # Log media
    if ENABLE_MESSAGE_LOGGING:
        log_message(
            user_id=user.id,
            chat_id=chat.id,
            message_id=message.message_id,
            message_text=message.caption,
            message_type=media_type
        )
    
    logger.info(f"Media message ({media_type}) from {user.id}")
    
    try:
        response = f"""
✓ <b>Media Received</b>

Type: <code>{media_type.upper()}</code>
File ID: <code>{file_id}</code>
"""
        
        if file_size:
            response += f"Size: <code>{file_size / 1024:.2f} KB</code>\n"
        
        response += f"""
Message ID: <code>{message.message_id}</code>
Chat ID: <code>{chat.id}</code>

<i>This is a demo handler. Configure your media processing logic in message_handlers.py</i>
        """
        
        await message.reply_text(
            response.strip(),
            parse_mode='HTML',
            quote=True
        )
    except TelegramError as e:
        logger.error(f"Failed to send media response: {e}")
