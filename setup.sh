#!/bin/bash
# Setup script for Telegram Bot

set -e

echo "🤖 Telegram Bot - Setup Script"
echo "=============================="
echo ""

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $PYTHON_VERSION"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📥 Upgrading pip..."
pip install --upgrade pip --quiet

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt --quiet

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env file..."
    cp .env.example .env
    echo "   Note: Update BOT_TOKEN in .env file"
else
    echo "✓ .env file already exists"
fi

# Create logs directory
if [ ! -d "logs" ]; then
    echo "📁 Creating logs directory..."
    mkdir -p logs
else
    echo "✓ Logs directory already exists"
fi

# Test imports
echo "🧪 Testing imports..."
python3 -c "
import bot
import config
import database
from handlers import command_handlers, message_handlers, callback_handlers
print('✓ All imports successful')
"

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "   1. Edit .env and add your BOT_TOKEN"
echo "   2. Run: source venv/bin/activate"
echo "   3. Run: python bot.py"
echo ""
