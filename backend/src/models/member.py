"""
Member Data Model

Represents a community member who can belong to multiple clubs.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import uuid


@dataclass
class Member:
    """
    A community member profile.

    Members can belong to multiple clubs and have interests
    that are used for RAG-based matching and recommendations.
    """

    # Identity
    id: Optional[int] = None
    uuid: str = field(default_factory=lambda: str(uuid.uuid4()))

    # Basic Info
    first_name: str = ""
    last_name: str = ""
    email: str = ""
    phone: Optional[str] = None

    # Profile
    bio: Optional[str] = None
    interests: list[str] = field(default_factory=list)  # ["hiking", "photography"]
    skills: list[str] = field(default_factory=list)  # ["python", "public speaking"]

    # Location
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None

    # Status
    is_active: bool = True
    is_archived: bool = False

    # Timestamps
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    @property
    def full_name(self) -> str:
        """Get full name."""
        return f"{self.first_name} {self.last_name}".strip()

    @property
    def location(self) -> str:
        """Get formatted location string."""
        parts = [p for p in [self.city, self.state, self.country] if p]
        return ", ".join(parts)

    @property
    def interests_text(self) -> str:
        """Get interests as a single string for embedding."""
        return ", ".join(self.interests)

    @property
    def embedding_text(self) -> str:
        """
        Get text representation for generating embeddings.
        Used for RAG semantic search.
        """
        parts = []
        if self.full_name:
            parts.append(f"Name: {self.full_name}")
        if self.bio:
            parts.append(f"Bio: {self.bio}")
        if self.interests:
            parts.append(f"Interests: {', '.join(self.interests)}")
        if self.skills:
            parts.append(f"Skills: {', '.join(self.skills)}")
        if self.location:
            parts.append(f"Location: {self.location}")
        return ". ".join(parts)

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "id": self.id,
            "uuid": self.uuid,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "full_name": self.full_name,
            "email": self.email,
            "phone": self.phone,
            "bio": self.bio,
            "interests": self.interests,
            "skills": self.skills,
            "city": self.city,
            "state": self.state,
            "country": self.country,
            "location": self.location,
            "is_active": self.is_active,
            "is_archived": self.is_archived,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Member":
        """Create Member from dictionary."""
        # Handle datetime fields
        created_at = data.get("created_at")
        if isinstance(created_at, str):
            created_at = datetime.fromisoformat(created_at)
        elif created_at is None:
            created_at = datetime.utcnow()

        updated_at = data.get("updated_at")
        if isinstance(updated_at, str):
            updated_at = datetime.fromisoformat(updated_at)
        elif updated_at is None:
            updated_at = datetime.utcnow()

        return cls(
            id=data.get("id"),
            uuid=data.get("uuid", str(uuid.uuid4())),
            first_name=data.get("first_name", ""),
            last_name=data.get("last_name", ""),
            email=data.get("email", ""),
            phone=data.get("phone"),
            bio=data.get("bio"),
            interests=data.get("interests", []),
            skills=data.get("skills", []),
            city=data.get("city"),
            state=data.get("state"),
            country=data.get("country"),
            is_active=data.get("is_active", True),
            is_archived=data.get("is_archived", False),
            created_at=created_at,
            updated_at=updated_at,
        )
