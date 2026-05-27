from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AuthTokens(BaseModel):
    user_id: int
    token: str
    expires_at_dt: Any
    used: int
    created_at_dt: Optional[Any]=None


class ReadAuthTokens(BaseModel):
    user_id: int
    token: str
    expires_at_dt: Any
    used: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EmailNotifications(BaseModel):
    user_id: int
    notification_type: str
    subject: str
    sent_at_dt: Optional[Any]=None
    status: str
    created_at_dt: Optional[Any]=None


class ReadEmailNotifications(BaseModel):
    user_id: int
    notification_type: str
    subject: str
    sent_at_dt: Optional[Any]=None
    status: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RankMilestones(BaseModel):
    user_id: int
    milestone_type: str
    queue_position_at_milestone: int
    referral_count_at_milestone: int
    reached_at_dt: Optional[Any]=None


class ReadRankMilestones(BaseModel):
    user_id: int
    milestone_type: str
    queue_position_at_milestone: int
    referral_count_at_milestone: int
    reached_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReferralLinkClicks(BaseModel):
    referral_code: str
    referrer_user_id: int
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: int
    clicked_at_dt: Optional[Any]=None


class ReadReferralLinkClicks(BaseModel):
    referral_code: str
    referrer_user_id: int
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: int
    clicked_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Referrals(BaseModel):
    referrer_id: int
    referred_user_id: int
    status: str
    created_at_dt: Optional[Any]=None


class ReadReferrals(BaseModel):
    referrer_id: int
    referred_user_id: int
    status: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    referral_code: str
    referred_by_code: Optional[str]=None
    signup_position: int
    confirmed_referral_count: int
    queue_position: int
    email_verified: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    referral_code: str
    referred_by_code: Optional[str]=None
    signup_position: int
    confirmed_referral_count: int
    queue_position: int
    email_verified: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WaitlistConfig(BaseModel):
    queue_jump_per_referral: int
    total_signup_count: int
    waitlist_open: int
    launch_date_dt: Optional[Any]=None


class ReadWaitlistConfig(BaseModel):
    queue_jump_per_referral: int
    total_signup_count: int
    waitlist_open: int
    launch_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmailNotifications(BaseModel):
    user_id: int = Field(...)
    notification_type: str = Field(..., max_length=50)
    subject: str = Field(..., max_length=255)
    sent_at_dt: Optional[str]=None
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmailNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    notification_type: str = Field(..., max_length=50)
    subject: str = Field(..., max_length=255)
    sent_at_dt: Optional[str]=None
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: int = Field(...)
    referral_code: str = Field(..., max_length=10)
    referred_by_code: Optional[str]=None
    signup_position: int = Field(...)
    confirmed_referral_count: int = Field(...)
    queue_position: int = Field(...)
    email_verified: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    referral_code: str = Field(..., max_length=10)
    referred_by_code: Optional[str]=None
    signup_position: int = Field(...)
    confirmed_referral_count: int = Field(...)
    queue_position: int = Field(...)
    email_verified: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWaitlistConfig(BaseModel):
    queue_jump_per_referral: Union[int, float] = Field(...)
    total_signup_count: Union[int, float] = Field(...)
    waitlist_open: Union[int, float] = Field(...)
    launch_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWaitlistConfigId(BaseModel):
    id: str = Field(..., max_length=100)
    queue_jump_per_referral: Union[int, float] = Field(...)
    total_signup_count: Union[int, float] = Field(...)
    waitlist_open: Union[int, float] = Field(...)
    launch_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAuthTokens(BaseModel):
    user_id: Union[int, float] = Field(...)
    token: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    used: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuthTokensId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    token: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    used: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReferrals(BaseModel):
    referrer_id: Union[int, float] = Field(...)
    referred_user_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralsId(BaseModel):
    id: str = Field(..., max_length=100)
    referrer_id: Union[int, float] = Field(...)
    referred_user_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRankMilestones(BaseModel):
    user_id: Union[int, float] = Field(...)
    milestone_type: str = Field(..., max_length=50)
    queue_position_at_milestone: Union[int, float] = Field(...)
    referral_count_at_milestone: Union[int, float] = Field(...)
    reached_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRankMilestonesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    milestone_type: str = Field(..., max_length=50)
    queue_position_at_milestone: Union[int, float] = Field(...)
    referral_count_at_milestone: Union[int, float] = Field(...)
    reached_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReferralLinkClicks(BaseModel):
    referral_code: str = Field(..., max_length=10)
    referrer_user_id: Union[int, float] = Field(...)
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: Union[int, float] = Field(...)
    clicked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralLinkClicksId(BaseModel):
    id: str = Field(..., max_length=100)
    referral_code: str = Field(..., max_length=10)
    referrer_user_id: Union[int, float] = Field(...)
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: Union[int, float] = Field(...)
    clicked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmailNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_email_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmailNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_email_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWaitlistConfigIdQueryParams(BaseModel):
    """Query parameter validation for get_waitlist_config_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWaitlistConfigIdQueryParams(BaseModel):
    """Query parameter validation for delete_waitlist_config_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAuthTokensIdQueryParams(BaseModel):
    """Query parameter validation for get_auth_tokens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuthTokensIdQueryParams(BaseModel):
    """Query parameter validation for delete_auth_tokens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReferralsIdQueryParams(BaseModel):
    """Query parameter validation for get_referrals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralsIdQueryParams(BaseModel):
    """Query parameter validation for delete_referrals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRankMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for get_rank_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRankMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rank_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReferralLinkClicksIdQueryParams(BaseModel):
    """Query parameter validation for get_referral_link_clicks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralLinkClicksIdQueryParams(BaseModel):
    """Query parameter validation for delete_referral_link_clicks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
