"""Tests for user profile analyzer."""

import pytest
from src.models import UserProfile, SkillLevel
from src.user_profile_analyzer import UserProfileAnalyzer


@pytest.fixture
def analyzer():
    """Create analyzer instance."""
    return UserProfileAnalyzer()


@pytest.fixture
def sample_user():
    """Create sample user profile."""
    return UserProfile(
        user_id="test123",
        name="Test User",
        email="test@example.com",
        current_skills={
            "Python": SkillLevel.BEGINNER,
            "JavaScript": SkillLevel.INTERMEDIATE
        },
        learning_goals=["Become a Full Stack Developer"],
        time_availability=10,
        preferred_topics=["Python", "Web Development"]
    )


def test_analyze_skill_gaps(analyzer, sample_user):
    """Test skill gap analysis."""
    target_skills = {
        "Python": SkillLevel.ADVANCED,
        "JavaScript": SkillLevel.EXPERT,
        "React": SkillLevel.INTERMEDIATE
    }
    
    gaps = analyzer.analyze_skill_gaps(sample_user, target_skills)
    
    assert len(gaps) == 3
    assert gaps["Python"]["gap_size"] == 2  # Beginner to Advanced
    assert gaps["JavaScript"]["gap_size"] == 2  # Intermediate to Expert
    assert gaps["React"]["gap_size"] == 2  # None to Intermediate
    assert gaps["Python"]["priority"] == "high"


def test_recommend_learning_focus(analyzer, sample_user):
    """Test learning focus recommendations."""
    skill_gaps = {
        "Python": {
            "current_level": SkillLevel.BEGINNER,
            "target_level": SkillLevel.ADVANCED,
            "gap_size": 2,
            "priority": "high"
        },
        "Docker": {
            "current_level": SkillLevel.BEGINNER,
            "target_level": SkillLevel.INTERMEDIATE,
            "gap_size": 1,
            "priority": "medium"
        }
    }
    
    priorities = analyzer.recommend_learning_focus(sample_user, skill_gaps)
    
    # Python should be first (higher gap + in preferred topics)
    assert priorities[0] == "Python"
    assert len(priorities) == 2


def test_estimate_learning_time(analyzer, sample_user):
    """Test learning time estimation."""
    skill_gaps = {
        "Python": {
            "gap_size": 2
        },
        "JavaScript": {
            "gap_size": 1
        }
    }
    
    hours = analyzer.estimate_learning_time(skill_gaps, sample_user)
    
    # 2 levels * 20 hours + 1 level * 20 hours = 60 hours
    assert hours == 60


def test_assess_readiness(analyzer, sample_user):
    """Test readiness assessment."""
    required_skills = {
        "Python": SkillLevel.BEGINNER,
        "JavaScript": SkillLevel.INTERMEDIATE
    }
    
    readiness = analyzer.assess_readiness(sample_user, required_skills)
    
    assert readiness["is_ready"] is True  # User meets requirements
    assert readiness["readiness_percentage"] == 100.0
    assert readiness["ready_skills"] == 2
    assert readiness["total_skills"] == 2


def test_assess_readiness_not_ready(analyzer, sample_user):
    """Test readiness when user is not ready."""
    required_skills = {
        "Python": SkillLevel.EXPERT,
        "Go": SkillLevel.ADVANCED,
        "Kubernetes": SkillLevel.INTERMEDIATE
    }
    
    readiness = analyzer.assess_readiness(sample_user, required_skills)
    
    assert readiness["is_ready"] is False
    assert readiness["readiness_percentage"] < 70
    assert "prerequisite" in readiness["recommendation"].lower()
