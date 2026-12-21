"""Models package - SQLModel database models.

This package contains all SQLModel models for the application.
Import models from here for consistency.
"""

from app.models.api_key import APIKey
from app.models.association_rule import AssociationRule
from app.models.association_rule import FrequentItemset
from app.models.audit_log import AuditAction
from app.models.audit_log import AuditLog
from app.models.base import BaseModel
from app.models.base import TenantBase
from app.models.consent_record import ConsentRecord
from app.models.customer import Customer
from app.models.device_token import DevicePlatform
from app.models.device_token import DeviceToken
from app.models.feature_flag import FeatureFlag
from app.models.file import File
from app.models.graveyard import Graveyard
from app.models.notification_preference import NotificationPreference
from app.models.oauth_account import OAuthAccount
from app.models.oauth_account import OAuthProvider
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.outbox import Outbox
from app.models.outbox import OutboxEvent
from app.models.product import Product
from app.models.product_return import ProductReturn
from app.models.region import Region
from app.models.tenant import Tenant
from app.models.totp_recovery_code import TotpRecoveryCode
from app.models.user import User
from app.models.user import UserRole
from app.models.webauthn_credential import WebAuthnCredential

__all__ = [
    "APIKey",
    "AssociationRule",
    "AuditAction",
    "AuditLog",
    "BaseModel",
    "Customer",
    "DevicePlatform",
    "DeviceToken",
    "FeatureFlag",
    "FrequentItemset",
    "File",
    "Graveyard",
    "ConsentRecord",
    "NotificationPreference",
    "OAuthAccount",
    "OAuthProvider",
    "Order",
    "OrderItem",
    "Outbox",
    "OutboxEvent",
    "Product",
    "ProductReturn",
    "Region",
    "Tenant",
    "TenantBase",
    "TotpRecoveryCode",
    "User",
    "UserRole",
    "WebAuthnCredential",
]
