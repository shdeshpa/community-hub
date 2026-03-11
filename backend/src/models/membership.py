"""
Membership Data Model

Represents a member's relationship to a club.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Literal
import uuid


MembershipRole = Literal["member", "organizer", "admin", "founder"]
MembershipStatus = Literal["active", "inactive", "pending", "suspended"]


@dataclass
class Membership:
    """
    A membership linking a Member to a Club.

    Tracks role, status, and activity within the club.
    """

    # Identity
    id: Optional[int] = None
    uuid: str = field(default_factory=lambda: str(uuid.uuid4()))

    # Foreign Keys
    member_id: int = 0
    club_id: int = 0

    # Membership Details
    role: MembershipRole = "member"
    status: MembershipStatus = "active"

    # Activity
    notes: Optional[str] = None
    contribution_score: int = 0  # Track engagement

    # Timestamps
    joined_at: datetime = field(default_factory=datetime.utcnow)
    last_active_at: Optional[datetime] = None

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "id": self.id,
            "uuid": self.uuid,
            "member_id": self.member_id,
            "club_id": self.club_id,
            "role": self.role,
            "status": self.status,
            "notes": self.notes,
            "contribution_score": self.contribution_score,
            "joined_at": self.joined_at.isoformat() if self.joined_at else None,
            "last_active_at": self.last_active_at.isoformat() if self.last_active_at else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Membership":
        """Create Membership from dictionary."""
        joined_at = data.get("joined_at")
        if isinstance(joined_at, str):
            joined_at = datetime.fromisoformat(joined_at)
        elif joined_at is None:
            joined_at = datetime.utcnow()

        last_active_at = data.get("last_active_at")
        if isinstance(last_active_at, str):
            last_active_at = datetime.fromisoformat(last_active_at)

        return cls(
            id=data.get("id"),
            uuid=data.get("uuid", str(uuid.uuid4())),
            member_id=data.get("member_id", 0),
            club_id=data.get("club_id", 0),
            role=data.get("role", "member"),
            status=data.get("status", "active"),
            notes=data.get("notes"),
            contribution_score=data.get("contribution_score", 0),
            joined_at=joined_at,
            last_active_at=last_active_at,
        )


@dataclass
class MembershipWithDetails:
    """
    Membership with related Member and Club details.
    Used for API responses and UI display.
    """

    membership: Membership
    member_name: str = ""
    member_email: str = ""
    club_name: str = ""
    club_type: str = ""

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        result = self.membership.to_dict()
        result.update({
            "member_name": self.member_name,
            "member_email": self.member_email,
            "club_name": self.club_name,
            "club_type": self.club_type,
        })
        return result
