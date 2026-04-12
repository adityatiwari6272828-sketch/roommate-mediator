"""Data models for roommate conflict mediation."""

from dataclasses import dataclass, asdict
from datetime import datetime
from enum import Enum
from typing import Optional, List, Dict, Any


class SeverityLevel(Enum):
    """Conflict severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TopicCategory(Enum):
    """Common conflict topics."""
    CLEANING = "cleaning"
    NOISE = "noise"
    GUESTS = "guests"
    BILLING = "billing"
    PERSONAL_SPACE = "personal_space"
    TEMPERATURE = "temperature"
    SCHEDULE = "schedule"
    FOOD = "food"
    OTHER = "other"


@dataclass
class Conflict:
    """Represents a single conflict incident."""
    person_a: str
    person_b: str
    topic: str
    severity: str
    timestamp: datetime
    description: str
    context: str
    resolved: bool = False
    resolution_date: Optional[datetime] = None
    resolution_notes: str = ""
    id: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['timestamp'] = self.timestamp.isoformat()
        data['resolution_date'] = self.resolution_date.isoformat() if self.resolution_date else None
        return data
    
    def to_hindsight_facts(self) -> Dict[str, Any]:
        """Convert to Hindsight world facts format."""
        return {
            "type": "conflict_incident",
            "person_a": self.person_a,
            "person_b": self.person_b,
            "topic": self.topic,
            "severity": self.severity,
            "timestamp": self.timestamp.isoformat(),
            "description": self.description,
            "context": self.context,
            "day_of_week": self.timestamp.strftime("%A").lower(),
            "hour_of_day": self.timestamp.hour
        }


@dataclass
class Observation:
    """Represents a consolidated observation about conflict patterns."""
    title: str
    description: str
    confidence: float  # 0.0 to 1.0
    pattern_type: str  # "temporal", "behavioral", "trigger", "correlation"
    evidence_count: int
    examples: List[str]
    recommendation: str
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class MediationRecommendation:
    """Mediation recommendation based on history."""
    recommendation_text: str
    reasoning: List[str]
    confidence: float
    success_probability: float
    similar_past_cases: List[str]
    next_steps: List[str]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class HouseholdInsight:
    """Overall household conflict insights."""
    total_conflicts: int
    conflict_trend: str  # "increasing", "stable", "decreasing"
    most_common_topic: str
    most_common_day: str
    average_resolution_time_hours: float
    relationship_health_scores: Dict[str, float]  # {("person_a", "person_b"): score}
    key_patterns: List[str]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class RoommateProfile:
    """Profile of a roommate for contextual understanding."""
    name: str
    work_schedule: str
    known_stressors: List[str]
    communication_preference: str
    conflict_resolution_style: str
    known_triggers: List[str]
    response_patterns: Dict[str, str]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
