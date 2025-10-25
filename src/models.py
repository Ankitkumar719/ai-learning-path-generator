"""Data models for the learning path generator."""

from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class SkillLevel(str, Enum):
    """Skill proficiency levels."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class LearningStyle(str, Enum):
    """Learning style preferences."""
    VISUAL = "visual"
    AUDITORY = "auditory"
    KINESTHETIC = "kinesthetic"
    READING_WRITING = "reading_writing"


class UserProfile(BaseModel):
    """User profile model."""
    user_id: str
    name: str
    email: str
    current_skills: Dict[str, SkillLevel] = Field(default_factory=dict)
    learning_goals: List[str] = Field(default_factory=list)
    learning_style: Optional[LearningStyle] = None
    time_availability: int = Field(default=5, description="Hours per week")
    preferred_topics: List[str] = Field(default_factory=list)
    completed_courses: List[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class LearningResource(BaseModel):
    """Learning resource model."""
    resource_id: str
    title: str
    description: str
    resource_type: str  # video, article, course, exercise, project
    topic: str
    skill_level: SkillLevel
    estimated_duration: int  # in minutes
    prerequisites: List[str] = Field(default_factory=list)
    url: Optional[str] = None
    rating: Optional[float] = None
    tags: List[str] = Field(default_factory=list)


class LearningPathStep(BaseModel):
    """A single step in a learning path."""
    step_number: int
    resource: LearningResource
    reasoning: str
    estimated_completion_time: int  # in minutes
    dependencies: List[int] = Field(default_factory=list)


class LearningPath(BaseModel):
    """Complete learning path model."""
    path_id: str
    user_id: str
    goal: str
    steps: List[LearningPathStep]
    total_duration: int  # in minutes
    difficulty_level: SkillLevel
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completion_percentage: float = 0.0


class ProgressUpdate(BaseModel):
    """Progress tracking model."""
    user_id: str
    path_id: str
    step_number: int
    completed: bool
    time_spent: int  # in minutes
    notes: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class SkillAssessment(BaseModel):
    """Skill assessment result."""
    user_id: str
    skill: str
    assessed_level: SkillLevel
    confidence_score: float = Field(ge=0.0, le=1.0)
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    recommended_focus: List[str] = Field(default_factory=list)
    assessment_date: datetime = Field(default_factory=datetime.utcnow)
