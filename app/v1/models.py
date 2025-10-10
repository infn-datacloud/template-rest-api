"""DB Models for app v1.

Remember: Avoid Annotated when using Relationship
"""

from sqlmodel import UniqueConstraint

from app.v1.schemas import CreationTime, ItemID
from app.v1.users.schemas import UserBase


class User(ItemID, CreationTime, UserBase, table=True):
    """Schema used to return User's data to clients."""

    __table_args__ = (
        UniqueConstraint("sub", "issuer", name="unique_sub_issuer_couple"),
    )
    __hash__ = object.__hash__
