"""
Constants and static data for the bot
"""

# Command descriptions for bot menu
COMMANDS = {
    "start": "Start the bot",
    "help": "Get help information",
    "stats": "View your statistics",
    "settings": "Configure your preferences",
    "admin": "Admin commands (admin only)",
}

# Help text sections
HELP_SECTIONS = {
    "commands": """
<b>📖 Available Commands:</b>

<b>/start</b> - Start or restart the bot
<b>/help</b> - Display this help message
<b>/stats</b> - View your personal statistics
<b>/settings</b> - Access preference settings
<b>/admin</b> - Admin panel (admin users only)
    """,
    
    "features": """
<b>🔹 Bot Features:</b>

• Message handling and logging
• User statistics tracking
• Rate limiting and abuse prevention
• Interactive inline buttons
• Media support (photos, documents, videos)
• Command system with admin controls
• Database persistence
• Error handling and recovery
    """,
    
    "tips": """
<b>💡 Tips & Tricks:</b>

• Use inline buttons for easy navigation
• Commands work in all contexts
• Your data is safely stored in our database
• Use /settings to customize your experience
• Report issues via /admin command (admin only)
    """,
}

# Error messages
ERROR_MESSAGES = {
    "not_found": "❌ The requested resource was not found.",
    "unauthorized": "❌ You don't have permission to access this.",
    "timeout": "⏱️ The request took too long. Please try again.",
    "server_error": "❌ A server error occurred. Please try again later.",
    "invalid_input": "❌ Invalid input. Please check your request.",
    "rate_limit": "⏱️ You're sending requests too quickly. Please slow down.",
}

# Success messages
SUCCESS_MESSAGES = {
    "settings_saved": "✅ Your settings have been saved.",
    "data_reset": "✅ Your data has been reset.",
    "preferences_updated": "✅ Your preferences have been updated.",
}

# Media type constants
MEDIA_TYPES = {
    "photo": "📷 Photo",
    "document": "📄 Document",
    "video": "🎥 Video",
    "audio": "🔊 Audio",
    "voice": "🎤 Voice",
    "video_note": "📹 Video Note",
    "animation": "🎬 Animation",
    "sticker": "🎨 Sticker",
}

# Admin panel options
ADMIN_OPTIONS = {
    "system_stats": "📊 System Statistics",
    "user_stats": "👥 User Analytics",
    "logs": "📋 System Logs",
    "maintenance": "🔧 Maintenance",
    "settings": "⚙️ Bot Settings",
}

# Settings options
SETTING_OPTIONS = {
    "notifications": "🔔 Notifications",
    "privacy": "🔒 Privacy",
    "language": "🌐 Language",
    "theme": "🎨 Theme",
    "other": "⚙️ Other",
}

# Language options
LANGUAGES = {
    "en": "🇺🇸 English",
    "es": "🇪🇸 Español",
    "fr": "🇫🇷 Français",
    "de": "🇩🇪 Deutsch",
    "pt": "🇵🇹 Português",
    "ru": "🇷🇺 Русский",
}

# Privacy levels
PRIVACY_LEVELS = {
    "strict": "🔐 Strict - Minimal data sharing",
    "balanced": "⚖️ Balanced - Standard features",
    "open": "🔓 Open - Full features",
}

# HTTP status codes for API responses
HTTP_CODES = {
    200: "OK",
    201: "Created",
    204: "No Content",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    429: "Too Many Requests",
    500: "Internal Server Error",
    503: "Service Unavailable",
}

# Time constants (in seconds)
TIME_CONSTANTS = {
    "minute": 60,
    "hour": 3600,
    "day": 86400,
    "week": 604800,
    "month": 2592000,
}

# Button actions
BUTTON_ACTIONS = {
    "confirm": "Confirm",
    "cancel": "Cancel",
    "back": "Back",
    "next": "Next",
    "previous": "Previous",
    "skip": "Skip",
    "done": "Done",
    "refresh": "Refresh",
}

# Emoji constants
EMOJI = {
    "check": "✅",
    "cross": "❌",
    "warning": "⚠️",
    "info": "ℹ️",
    "clock": "🕐",
    "user": "👤",
    "users": "👥",
    "stats": "📊",
    "settings": "⚙️",
    "admin": "👨‍💼",
    "lock": "🔒",
    "unlock": "🔓",
    "error": "❌",
    "success": "✅",
}
