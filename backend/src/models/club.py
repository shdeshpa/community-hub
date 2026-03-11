"""
Club Data Model

Represents a community club with type-specific schemas.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Literal
import uuid


# Club types with their specific schema definitions
CLUB_TYPE_SCHEMAS = {
    "sports": {
        "skill_levels": ["beginner", "intermediate", "advanced"],
        "equipment_provided": False,
        "court_location": "",
        "max_players_per_session": 20,
    },
    "reading": {
        "current_book": "",
        "genre_focus": [],
        "meeting_format": "hybrid",  # in-person, virtual, hybrid
        "books_per_month": 1,
    },
    "tech": {
        "focus_areas": [],  # ["AI", "Web Dev", "Cloud"]
        "project_based": False,
        "hackathons": False,
        "skill_level": "all",  # beginner, intermediate, advanced, all
    },
    "social": {
        "event_types": [],  # ["networking", "parties", "outings"]
        "age_group": "all",  # 20s, 30s, 40s, seniors, all
        "family_friendly": True,
    },
    "hobby": {
        "hobby_type": "",  # photography, gardening, cooking, etc.
        "supplies_provided": False,
        "outdoor_activities": False,
    },
    "professional": {
        "industry": "",
        "networking_focus": True,
        "mentorship_program": False,
        "job_board": False,
    },
}

ClubType = Literal["sports", "reading", "tech", "social", "hobby", "professional"]


@dataclass
class Club:
    """
    A community club that members can join.

    Each club has a type (sports, reading, tech, etc.) with
    type-specific fields stored in schema_data.
    """

    # Identity
    id: Optional[int] = None
    uuid: str = field(default_factory=lambda: str(uuid.uuid4()))

    # Basic Info
    name: str = ""
    club_type: ClubType = "social"
    description: str = ""
    tagline: Optional[str] = None

    # Contact
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    website: Optional[str] = None

    # Location
    location: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    meeting_schedule: Optional[str] = None  # "Every Saturday 10am"

    # Capacity
    max_members: Optional[int] = None

    # Type-specific data (JSON stored)
    schema_data: dict = field(default_factory=dict)

    # Status
    is_active: bool = True
    is_archived: bool = False

    # Timestamps
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        """Initialize schema_data with defaults for club type."""
        if not self.schema_data and self.club_type in CLUB_TYPE_SCHEMAS:
            self.schema_data = CLUB_TYPE_SCHEMAS[self.club_type].copy()

    @property
    def embedding_text(self) -> str:
        """
        Get text representation for generating embeddings.
        Used for RAG semantic search.
        """
        parts = [f"Club: {self.name}"]
        parts.append(f"Type: {self.club_type}")
        if self.description:
            parts.append(f"Description: {self.description}")
        if self.tagline:
            parts.append(f"Tagline: {self.tagline}")

        # Add type-specific info
        if self.club_type == "tech" and self.schema_data.get("focus_areas"):
            parts.append(f"Focus areas: {', '.join(self.schema_data['focus_areas'])}")
        elif self.club_type == "reading" and self.schema_data.get("genre_focus"):
            parts.append(f"Genres: {', '.join(self.schema_data['genre_focus'])}")
        elif self.club_type == "sports" and self.schema_data.get("skill_levels"):
            parts.append(f"Skill levels: {', '.join(self.schema_data['skill_levels'])}")

        if self.location:
            parts.append(f"Location: {self.location}")

        return ". ".join(parts)

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "id": self.id,
            "uuid": self.uuid,
            "name": self.name,
            "club_type": self.club_type,
            "description": self.description,
            "tagline": self.tagline,
            "contact_email": self.contact_email,
            "contact_phone": self.contact_phone,
            "website": self.website,
            "location": self.location,
            "city": self.city,
            "state": self.state,
            "meeting_schedule": self.meeting_schedule,
            "max_members": self.max_members,
            "schema_data": self.schema_data,
            "is_active": self.is_active,
            "is_archived": self.is_archived,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Club":
        """Create Club from dictionary."""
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
            name=data.get("name", ""),
            club_type=data.get("club_type", "social"),
            description=data.get("description", ""),
            tagline=data.get("tagline"),
            contact_email=data.get("contact_email"),
            contact_phone=data.get("contact_phone"),
            website=data.get("website"),
            location=data.get("location"),
            city=data.get("city"),
            state=data.get("state"),
            meeting_schedule=data.get("meeting_schedule"),
            max_members=data.get("max_members"),
            schema_data=data.get("schema_data", {}),
            is_active=data.get("is_active", True),
            is_archived=data.get("is_archived", False),
            created_at=created_at,
            updated_at=updated_at,
        )

    @classmethod
    def get_schema_for_type(cls, club_type: ClubType) -> dict:
        """Get the default schema for a club type."""
        return CLUB_TYPE_SCHEMAS.get(club_type, {}).copy()
