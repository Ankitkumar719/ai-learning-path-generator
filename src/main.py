"""Main entry point and example usage."""

import uuid
from datetime import datetime

from src.models import UserProfile, SkillLevel, LearningResource, ProgressUpdate
from src.user_profile_analyzer import UserProfileAnalyzer
from src.learning_path_generator import LearningPathGenerator
from src.progress_tracker import ProgressTracker
from src.ai_engine import AIEngine, AIProvider


def create_sample_resources() -> list[LearningResource]:
    """Create sample learning resources."""
    return [
        LearningResource(
            resource_id="1",
            title="Python Basics for Beginners",
            description="Introduction to Python programming",
            resource_type="video",
            topic="Python",
            skill_level=SkillLevel.BEGINNER,
            estimated_duration=120,
            url="https://example.com/python-basics",
            rating=4.5,
            tags=["python", "programming", "basics"]
        ),
        LearningResource(
            resource_id="2",
            title="Intermediate Python: OOP Concepts",
            description="Learn object-oriented programming in Python",
            resource_type="course",
            topic="Python",
            skill_level=SkillLevel.INTERMEDIATE,
            estimated_duration=240,
            prerequisites=["Python Basics"],
            url="https://example.com/python-oop",
            rating=4.7,
            tags=["python", "oop", "intermediate"]
        ),
        LearningResource(
            resource_id="3",
            title="Machine Learning Fundamentals",
            description="Introduction to ML concepts and algorithms",
            resource_type="course",
            topic="Machine Learning",
            skill_level=SkillLevel.INTERMEDIATE,
            estimated_duration=360,
            prerequisites=["Python", "Statistics"],
            url="https://example.com/ml-fundamentals",
            rating=4.8,
            tags=["machine-learning", "ai", "data-science"]
        ),
        LearningResource(
            resource_id="4",
            title="Deep Learning with PyTorch",
            description="Advanced deep learning techniques",
            resource_type="project",
            topic="Machine Learning",
            skill_level=SkillLevel.ADVANCED,
            estimated_duration=480,
            prerequisites=["Machine Learning Fundamentals"],
            url="https://example.com/deep-learning",
            rating=4.6,
            tags=["deep-learning", "pytorch", "neural-networks"]
        ),
    ]


def example_basic_usage():
    """Demonstrate basic usage of the learning path generator."""
    print("=== AI-Powered Learning Path Generator ===\n")
    
    # Create a user profile
    user = UserProfile(
        user_id=str(uuid.uuid4()),
        name="Alice",
        email="alice@example.com",
        current_skills={
            "Python": SkillLevel.BEGINNER,
        },
        learning_goals=["Become a Machine Learning Engineer"],
        learning_style="visual",
        time_availability=10,  # 10 hours per week
        preferred_topics=["Machine Learning", "Python"]
    )
    
    print(f"User Profile: {user.name}")
    print(f"Current Skills: {user.current_skills}")
    print(f"Goal: {user.learning_goals[0]}\n")
    
    # Create sample resources
    resources = create_sample_resources()
    print(f"Available Resources: {len(resources)}\n")
    
    # Analyze user profile
    analyzer = UserProfileAnalyzer()
    target_skills = {
        "Python": SkillLevel.ADVANCED,
        "Machine Learning": SkillLevel.INTERMEDIATE
    }
    
    skill_gaps = analyzer.analyze_skill_gaps(user, target_skills)
    print("Skill Gap Analysis:")
    for skill, gap in skill_gaps.items():
        print(f"  {skill}: {gap['current_level']} → {gap['target_level']} (Gap: {gap['gap_size']} levels)")
    
    estimated_hours = analyzer.estimate_learning_time(skill_gaps, user)
    print(f"\nEstimated Learning Time: {estimated_hours} hours")
    print(f"Estimated Duration: {estimated_hours / user.time_availability:.1f} weeks\n")
    
    # Generate learning path
    generator = LearningPathGenerator(resource_database=resources)
    learning_path = generator.generate_path(
        user_profile=user,
        goal=user.learning_goals[0],
        target_skills=target_skills
    )
    
    print(f"Generated Learning Path: {learning_path.path_id}")
    print(f"Difficulty: {learning_path.difficulty_level}")
    print(f"Total Duration: {learning_path.total_duration} minutes ({learning_path.total_duration / 60:.1f} hours)")
    print(f"\nLearning Steps ({len(learning_path.steps)}):")
    
    for step in learning_path.steps:
        print(f"\n  Step {step.step_number}: {step.resource.title}")
        print(f"    Type: {step.resource.resource_type}")
        print(f"    Level: {step.resource.skill_level}")
        print(f"    Duration: {step.estimated_completion_time} minutes")
        print(f"    Reasoning: {step.reasoning}")
    
    # Track progress
    print("\n\n=== Simulating Progress Tracking ===\n")
    tracker = ProgressTracker()
    
    # Record some progress
    progress1 = ProgressUpdate(
        user_id=user.user_id,
        path_id=learning_path.path_id,
        step_number=1,
        completed=True,
        time_spent=130,
        notes="Great introduction!"
    )
    tracker.record_progress(progress1)
    
    progress2 = ProgressUpdate(
        user_id=user.user_id,
        path_id=learning_path.path_id,
        step_number=2,
        completed=False,
        time_spent=45,
        notes="Still working on this"
    )
    tracker.record_progress(progress2)
    
    # Get completion status
    status = tracker.get_completion_status(user.user_id, learning_path.path_id, learning_path)
    print("Progress Status:")
    print(f"  Completed: {status['completed_steps']}/{status['total_steps']} steps")
    print(f"  Completion: {status['completion_percentage']:.1f}%")
    print(f"  Time Spent: {status['time_spent_minutes']} minutes")
    
    # Get insights
    insights = tracker.get_insights(user.user_id, learning_path.path_id, learning_path)
    print("\nInsights:")
    for insight in insights['insights']:
        print(f"  • {insight}")
    print("\nRecommendations:")
    for rec in insights['recommendations']:
        print(f"  • {rec}")


def example_with_ai():
    """Demonstrate AI-enhanced features (requires API keys)."""
    print("\n\n=== AI-Enhanced Features ===\n")
    
    try:
        # Initialize AI engine (requires OPENAI_API_KEY or ANTHROPIC_API_KEY in .env)
        ai_engine = AIEngine(provider=AIProvider.OPENAI)
        
        user = UserProfile(
            user_id=str(uuid.uuid4()),
            name="Bob",
            email="bob@example.com",
            current_skills={"Python": SkillLevel.INTERMEDIATE},
            learning_goals=["Master Data Science"],
            learning_style="kinesthetic",
            time_availability=15
        )
        
        print("Using AI to assess skills and generate insights...")
        print("(This requires valid API keys in .env file)")
        
        # AI skill assessment
        # assessment = ai_engine.assess_skill_level(user, "Python")
        # print(f"AI Skill Assessment: {assessment.assessed_level}")
        
        print("\nAI features are available but require API keys.")
        print("Set OPENAI_API_KEY or ANTHROPIC_API_KEY in your .env file to use them.")
        
    except Exception as e:
        print(f"AI features not available: {e}")
        print("Set up your .env file with API keys to enable AI features.")


def main():
    """Main entry point."""
    # Run basic example
    example_basic_usage()
    
    # Show AI capabilities
    example_with_ai()
    
    print("\n\n=== Example Complete ===")
    print("To use this in your own code, import the modules and create instances as shown above.")


if __name__ == "__main__":
    main()
