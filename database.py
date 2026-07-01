"""
Database module for user and chat data persistence
"""

import logging
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, Text, BigInteger
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

from config import DATABASE_URL, DB_ECHO

logger = logging.getLogger(__name__)

# Create base for ORM models
Base = declarative_base()

# Create engine
if DATABASE_URL.startswith('sqlite'):
    # SQLite configuration
    engine = create_engine(
        DATABASE_URL,
        echo=DB_ECHO,
        connect_args={'check_same_thread': False},
        poolclass=StaticPool
    )
else:
    # PostgreSQL or other databases
    engine = create_engine(
        DATABASE_URL,
        echo=DB_ECHO,
        pool_pre_ping=True
    )

SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


class User(Base):
    """User model"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, unique=True, nullable=False, index=True)
    username = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    is_bot = Column(Boolean, default=False)
    is_premium = Column(Boolean, default=False)
    is_blocked = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_interaction = Column(DateTime, nullable=True)
    
    def __repr__(self) -> str:
        return f"<User {self.user_id}: {self.username}>"


class Chat(Base):
    """Chat model"""
    __tablename__ = 'chats'
    
    id = Column(Integer, primary_key=True)
    chat_id = Column(BigInteger, unique=True, nullable=False, index=True)
    chat_type = Column(String(50), nullable=False)  # private, group, supergroup, channel
    title = Column(String(255), nullable=True)
    username = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<Chat {self.chat_id}: {self.title}>"


class UserStats(Base):
    """User statistics model"""
    __tablename__ = 'user_stats'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    messages_sent = Column(Integer, default=0)
    commands_used = Column(Integer, default=0)
    media_sent = Column(Integer, default=0)
    total_interactions = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<UserStats {self.user_id}: {self.total_interactions} interactions>"


class MessageLog(Base):
    """Message logging model"""
    __tablename__ = 'message_logs'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    chat_id = Column(BigInteger, nullable=False, index=True)
    message_id = Column(BigInteger, nullable=False)
    message_text = Column(Text, nullable=True)
    message_type = Column(String(50), nullable=False)  # text, photo, video, etc.
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self) -> str:
        return f"<MessageLog {self.message_id}: {self.message_type}>"


class AttendanceSession(Base):
    """Attendance session model - represents a single attendance event"""
    __tablename__ = 'attendance_sessions'
    
    id = Column(Integer, primary_key=True)
    chat_id = Column(BigInteger, nullable=False, index=True)
    title = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_by = Column(BigInteger, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    closed_at = Column(DateTime, nullable=True)
    
    def __repr__(self) -> str:
        return f"<AttendanceSession {self.id}: {self.title or 'Untitled'}>"


class AttendanceRecord(Base):
    """Attendance record model - tracks individual user attendance"""
    __tablename__ = 'attendance_records'
    
    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, nullable=False, index=True)
    user_id = Column(BigInteger, nullable=False, index=True)
    username = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    status = Column(String(50), default='present')  # present, late, absent
    marked_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<AttendanceRecord session={self.session_id} user={self.user_id}>"


async def init_db() -> None:
    """Initialize database tables"""
    try:
        Base.metadata.create_all(engine)
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise


def get_db() -> Session:
    """Get database session"""
    return SessionLocal()


def get_or_create_user(user_id: int, username: str = None, first_name: str = None,
                       last_name: str = None) -> User:
    """Get or create a user"""
    db = get_db()
    try:
        user = db.query(User).filter(User.user_id == user_id).first()
        if not user:
            user = User(
                user_id=user_id,
                username=username,
                first_name=first_name,
                last_name=last_name
            )
            db.add(user)
        else:
            # Update user info
            user.username = username or user.username
            user.first_name = first_name or user.first_name
            user.last_name = last_name or user.last_name
            user.updated_at = datetime.utcnow()
        
        user.last_interaction = datetime.utcnow()
        db.commit()
        return user
    except Exception as e:
        logger.error(f"Error getting or creating user {user_id}: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def get_user_stats(user_id: int) -> UserStats:
    """Get user statistics"""
    db = get_db()
    try:
        stats = db.query(UserStats).filter(UserStats.user_id == user_id).first()
        if not stats:
            stats = UserStats(user_id=user_id)
            db.add(stats)
            db.commit()
        return stats
    except Exception as e:
        logger.error(f"Error getting stats for user {user_id}: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def log_message(user_id: int, chat_id: int, message_id: int, message_text: str = None,
                message_type: str = 'text') -> None:
    """Log a message"""
    db = get_db()
    try:
        log_entry = MessageLog(
            user_id=user_id,
            chat_id=chat_id,
            message_id=message_id,
            message_text=message_text[:500] if message_text else None,  # Limit text length
            message_type=message_type
        )
        db.add(log_entry)
        db.commit()
    except Exception as e:
        logger.error(f"Error logging message: {e}")
        db.rollback()
    finally:
        db.close()


def update_user_stats(user_id: int, message_type: str = 'text') -> None:
    """Update user statistics"""
    db = get_db()
    try:
        stats = db.query(UserStats).filter(UserStats.user_id == user_id).first()
        if not stats:
            stats = UserStats(user_id=user_id)
            db.add(stats)
        
        stats.total_interactions += 1
        
        if message_type == 'text':
            stats.messages_sent += 1
        elif message_type == 'command':
            stats.commands_used += 1
        elif message_type in ['photo', 'video', 'document', 'audio']:
            stats.media_sent += 1
        
        stats.updated_at = datetime.utcnow()
        db.commit()
    except Exception as e:
        logger.error(f"Error updating stats for user {user_id}: {e}")
        db.rollback()
    finally:
        db.close()
