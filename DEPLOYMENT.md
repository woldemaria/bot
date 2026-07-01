# Deployment Guide

## Quick Start

### 1. Local Development

```bash
# Setup
bash setup.sh

# Configure
nano .env  # Add your BOT_TOKEN

# Run
source venv/bin/activate
python bot.py
```

### 2. Docker Deployment

```bash
# Build image
docker build -t telegram-bot .

# Run container
docker run -e BOT_TOKEN=your_token telegram-bot
```

### 3. Docker Compose (with PostgreSQL)

```bash
# Setup environment
cp .env.example .env
nano .env  # Configure BOT_TOKEN and ADMIN_USER_IDS

# Start services
docker-compose up -d

# View logs
docker-compose logs -f telegram-bot

# Stop services
docker-compose down
```

## Production Deployment

### Linux (systemd)

1. Create service file:
```bash
sudo nano /etc/systemd/system/telegram-bot.service
```

2. Add configuration:
```ini
[Unit]
Description=Telegram Bot
After=network.target

[Service]
Type=simple
User=telegrambot
WorkingDirectory=/home/telegrambot/telegramBot
Environment="PATH=/home/telegrambot/telegramBot/venv/bin"
ExecStart=/home/telegrambot/telegramBot/venv/bin/python /home/telegrambot/telegramBot/bot.py
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

3. Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
```

### Nginx Reverse Proxy (optional for webhook)

```nginx
server {
    listen 443 ssl http2;
    server_name bot.example.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location / {
        proxy_pass http://localhost:8443;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Monitoring

### Log Rotation

Logs rotate automatically at 10MB. View logs:
```bash
tail -f logs/bot.log
```

### Database Backup

```bash
# SQLite
cp telegram_bot.db telegram_bot.db.backup

# PostgreSQL
pg_dump -U postgres telegram_bot > backup.sql
```

## Scaling

For high-load deployments:

1. Use PostgreSQL instead of SQLite
2. Enable Redis caching
3. Run multiple bot instances with load balancing
4. Use environment-based configuration management

## Troubleshooting

### Bot not starting
```bash
python -m py_compile bot.py config.py  # Check syntax
python bot.py  # Run directly to see errors
```

### Database errors
```bash
# Reset database
rm telegram_bot.db
python bot.py  # Recreate
```

### High memory usage
- Reduce MESSAGE_LOG retention
- Implement cache expiration
- Use database connection pooling
