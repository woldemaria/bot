"""
Advanced handlers for more complex functionality
This module contains handlers for advanced features like inline queries, 
games, payments, and miniapp interactions based on Bot API features.
"""

import logging
from telegram import Update, InlineQueryResultArticle, InputTextMessageContent
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)


async def handle_inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Handle inline queries - allows users to query the bot from any chat
    
    This enables bot usage in any chat via @botname query pattern
    Useful for searching, sharing content, or calculator-like functions
    """
    query = update.inline_query.query
    
    if not query:
        return
    
    # Example: Simple search functionality
    results = [
        InlineQueryResultArticle(
            id="1",
            title="Test Result",
            description=f"Query: {query}",
            input_message_content=InputTextMessageContent(
                message_text=f"Result for query: {query}"
            )
        )
    ]
    
    try:
        await update.inline_query.answer(results)
    except Exception as e:
        logger.error(f"Error in inline query: {e}")


async def handle_chosen_inline_result(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle when user selects inline query result"""
    result_id = update.chosen_inline_result.result_id
    logger.info(f"Inline result chosen: {result_id}")


async def handle_pre_checkout_query(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Handle pre-checkout queries for payment processing
    
    This is called when user clicks the payment button
    Use this to validate payment before processing
    """
    query = update.pre_checkout_query
    
    # Validate payment
    is_valid = True
    
    if is_valid:
        await query.answer(ok=True)
    else:
        await query.answer(ok=False, error_message="Payment validation failed")


async def handle_successful_payment(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle successful payment"""
    payment = update.message.successful_payment
    
    logger.info(f"Payment successful: {payment.total_amount}")
    
    try:
        await update.message.reply_text(
            f"✅ Payment successful!\n\n"
            f"Amount: {payment.total_amount / 100:.2f} {payment.currency}\n"
            f"Transaction ID: {payment.provider_payment_charge_id}"
        )
    except Exception as e:
        logger.error(f"Error handling payment: {e}")
