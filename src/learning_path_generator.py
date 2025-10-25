"""Core learning path generation engine."""

import uuid
from typing import List, Dict, Optional
from datetime import datetime

from src.models import (
    UserProfile, LearningPath, LearningPathStep, 
    LearningResource, SkillLevel
)
from src.user_profile_analyzer import UserProfileAnalyzer


class LearningPathGenerator:
    """Generates personalized learning paths based on user profiles and goals."""
    
    def __init__(self, resource_database: Optional[List[LearningResource]] = None):
        """
        Initialize the learning path generator.
        
        Args:
            resource_database: List of available learning resources
        """
        self.resource_database = resource_database or []
        self.profile_analyzer = UserProfileAnalyzer()
    
    def generate_path(
        self,
        user_profile: UserProfile,
        goal: str,
        target_skills: Dict[str, SkillLevel]
    ) -> LearningPath:
        """
        Generate a personalized learning path.
        
        Args:
            user_profile: User's profile and current skills
            goal: Learning goal description
            target_skills: Target skills and their desired levels
            
        Returns:
            Generated learning path
        """
        # Analyze skill gaps
        skill_gaps = self.profile_analyzer.analyze_skill_gaps(
            user_profile, target_skills
        )
        
        # Get prioritized skills to learn
        prioritized_skills = self.profile_analyzer.recommend_learning_focus(
            user_profile, skill_gaps
        )
        
        # Generate learning steps
        steps = self._create_learning_steps(
            user_profile,
            prioritized_skills,
            skill_gaps
        )
        
        # Calculate total duration
        total_duration = sum(step.estimated_completion_time for step in steps)
        
        # Determine overall difficulty
        difficulty_level = self._determine_difficulty(target_skills)
        
        # Create learning path
        learning_path = LearningPath(
            path_id=str(uuid.uuid4()),
            user_id=user_profile.user_id,
            goal=goal,
            steps=steps,
            total_duration=total_duration,
            difficulty_level=difficulty_level
        )
        
        return learning_path
    
    def _create_learning_steps(
        self,
        user_profile: UserProfile,
        prioritized_skills: List[str],
        skill_gaps: Dict[str, Dict]
    ) -> List[LearningPathStep]:
        """Create ordered learning steps based on skill priorities."""
        steps = []
        step_number = 1
        
        for skill in prioritized_skills:
            gap_info = skill_gaps[skill]
            
            # Only create steps for skills with gaps
            if gap_info["gap_size"] > 0:
                # Find appropriate resources for this skill
                resources = self._find_resources_for_skill(
                    skill,
                    gap_info["current_level"],
                    gap_info["target_level"],
                    user_profile
                )
                
                # Create steps for each resource
                for resource in resources:
                    step = LearningPathStep(
                        step_number=step_number,
                        resource=resource,
                        reasoning=f"Build {skill} skills from {gap_info['current_level']} to {gap_info['target_level']}",
                        estimated_completion_time=resource.estimated_duration,
                        dependencies=self._find_dependencies(step_number, steps)
                    )
                    steps.append(step)
                    step_number += 1
        
        return steps
    
    def _find_resources_for_skill(
        self,
        skill: str,
        current_level: SkillLevel,
        target_level: SkillLevel,
        user_profile: UserProfile
    ) -> List[LearningResource]:
        """Find appropriate learning resources for a skill gap."""
        # Filter resources by skill/topic and level
        suitable_resources = [
            resource for resource in self.resource_database
            if skill.lower() in resource.topic.lower()
            and self._is_appropriate_level(resource.skill_level, current_level, target_level)
        ]
        
        # Sort by rating and user preferences
        suitable_resources.sort(
            key=lambda r: (
                -1 if r.rating is None else -r.rating,
                0 if user_profile.learning_style is None 
                else -1 if self._matches_learning_style(r, user_profile.learning_style)
                else 0
            )
        )
        
        # Return top resources (limit to 3 per skill)
        return suitable_resources[:3]
    
    def _is_appropriate_level(
        self,
        resource_level: SkillLevel,
        current_level: SkillLevel,
        target_level: SkillLevel
    ) -> bool:
        """Check if a resource's level is appropriate for the skill gap."""
        level_hierarchy = {
            SkillLevel.BEGINNER: 1,
            SkillLevel.INTERMEDIATE: 2,
            SkillLevel.ADVANCED: 3,
            SkillLevel.EXPERT: 4
        }
        
        resource_value = level_hierarchy[resource_level]
        current_value = level_hierarchy[current_level]
        target_value = level_hierarchy[target_level]
        
        # Resource should be between current and target, or one level above current
        return current_value <= resource_value <= target_value + 1
    
    def _matches_learning_style(
        self,
        resource: LearningResource,
        learning_style: str
    ) -> bool:
        """Check if resource matches user's learning style."""
        style_mappings = {
            "visual": ["video", "infographic", "diagram"],
            "auditory": ["podcast", "audio", "lecture"],
            "kinesthetic": ["exercise", "project", "lab"],
            "reading_writing": ["article", "book", "documentation"]
        }
        
        preferred_types = style_mappings.get(learning_style, [])
        return any(ptype in resource.resource_type.lower() for ptype in preferred_types)
    
    def _find_dependencies(
        self,
        current_step: int,
        existing_steps: List[LearningPathStep]
    ) -> List[int]:
        """Find prerequisite steps for the current step."""
        # Simple heuristic: steps depend on previous steps in the same topic area
        dependencies = []
        
        if current_step > 1 and existing_steps:
            # Most recent step is typically a dependency
            dependencies.append(existing_steps[-1].step_number)
        
        return dependencies
    
    def _determine_difficulty(
        self,
        target_skills: Dict[str, SkillLevel]
    ) -> SkillLevel:
        """Determine overall difficulty based on target skills."""
        level_values = {
            SkillLevel.BEGINNER: 1,
            SkillLevel.INTERMEDIATE: 2,
            SkillLevel.ADVANCED: 3,
            SkillLevel.EXPERT: 4
        }
        
        if not target_skills:
            return SkillLevel.BEGINNER
        
        # Average of target skill levels
        avg_level = sum(level_values[level] for level in target_skills.values()) / len(target_skills)
        
        # Map back to skill level
        if avg_level <= 1.5:
            return SkillLevel.BEGINNER
        elif avg_level <= 2.5:
            return SkillLevel.INTERMEDIATE
        elif avg_level <= 3.5:
            return SkillLevel.ADVANCED
        else:
            return SkillLevel.EXPERT
    
    def adapt_path(
        self,
        learning_path: LearningPath,
        completed_steps: List[int],
        user_feedback: Optional[Dict] = None
    ) -> LearningPath:
        """
        Adapt an existing learning path based on progress and feedback.
        
        Args:
            learning_path: Current learning path
            completed_steps: List of completed step numbers
            user_feedback: Optional user feedback for adaptation
            
        Returns:
            Adapted learning path
        """
        # Update completion percentage
        total_steps = len(learning_path.steps)
        completed_count = len(completed_steps)
        learning_path.completion_percentage = (completed_count / total_steps * 100) if total_steps > 0 else 0
        
        # Remove completed steps from remaining path
        remaining_steps = [
            step for step in learning_path.steps 
            if step.step_number not in completed_steps
        ]
        
        # If user feedback indicates difficulty, adjust remaining steps
        if user_feedback and user_feedback.get("difficulty") == "too_hard":
            # Could add intermediate resources or slow down progression
            pass
        elif user_feedback and user_feedback.get("difficulty") == "too_easy":
            # Could remove beginner resources or speed up progression
            pass
        
        learning_path.steps = remaining_steps
        learning_path.updated_at = datetime.utcnow()
        
        return learning_path
