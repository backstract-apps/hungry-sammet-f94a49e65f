from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class AdminUsers(Base):
    __tablename__ = "admin_users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AuthTokens(Base):
    __tablename__ = "auth_tokens"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    token = Column(String)
    expires_at_dt = Column(DateTime, server_default=text_sql("now()"))
    used = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class EmailNotifications(Base):
    __tablename__ = "email_notifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    notification_type = Column(String)
    subject = Column(String)
    sent_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RankMilestones(Base):
    __tablename__ = "rank_milestones"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    milestone_type = Column(String)
    queue_position_at_milestone = Column(Integer)
    referral_count_at_milestone = Column(Integer)
    reached_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ReferralLinkClicks(Base):
    __tablename__ = "referral_link_clicks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    referral_code = Column(String)
    referrer_user_id = Column(Integer)
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)
    converted = Column(Integer)
    clicked_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Referrals(Base):
    __tablename__ = "referrals"

    id = Column(Integer, primary_key=True, autoincrement=True)
    referrer_id = Column(Integer)
    referred_user_id = Column(Integer)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserProfiles(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    referral_code = Column(String)
    referred_by_code = Column(String, nullable=True)
    signup_position = Column(Integer)
    confirmed_referral_count = Column(Integer)
    queue_position = Column(Integer)
    email_verified = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class WaitlistConfig(Base):
    __tablename__ = "waitlist_config"

    id = Column(Integer, primary_key=True, autoincrement=True)
    queue_jump_per_referral = Column(Integer)
    total_signup_count = Column(Integer)
    waitlist_open = Column(Integer)
    launch_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


