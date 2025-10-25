"""User profile analysis and skill gap identification."""

from typing import List, Dict
from src.models import UserProfile, SkillLevel, SkillAssessment


class UserProfileAnalyzer:
    """Analyzes user profiles to identify skill gaps and learning needs."""
    
    def __init__(self):
        self.skill_hierarchy = {
            SkillLevel.BEGINNER: 1,
            SkillLevel.INTERMEDIATE: 2,
            SkillLevel.ADVANCED: 3,
            SkillLevel.EXPERT: 4
        }
    
    def analyze_skill_gaps(
        self, 
        user_profile: UserProfile, 
        target_skills: Dict[str, SkillLevel]
    ) -> Dict[str, Dict]:
        """
        Identify skill gaps between current and target skills.
        
        Args:
            user_profile: User's current profile
            target_skills: Target skills needed for learning goals
            
        Returns:
            Dictionary mapping skills to gap analysis
        """
        gaps = {}
        
        for skill, target_level in target_skills.items():
            current_level = user_profile.current_skills.get(skill, SkillLevel.BEGINNER)
            
            current_value = self.skill_hierarchy[current_level]
            target_value = self.skill_hierarchy[target_level]
            
            gap_size = target_value - current_value
            
            gaps[skill] = {
                "current_level": current_level,
                "target_level": target_level,
                "gap_size": gap_size,
                "priority": "high" if gap_size >= 2 else "medium" if gap_size == 1 else "low"
            }
        
        return gaps
    
    def recommend_learning_focus(
        self, 
        user_profile: UserProfile,
        skill_gaps: Dict[str, Dict]
    ) -> List[str]:
        """
        Recommend which skills to focus on based on gaps and user preferences.
        
        Args:
            user_profile: User's profile
            skill_gaps: Analyzed skill gaps
            
        Returns:
            Ordered list of skills to focus on
        """
        # Sort skills by gap size and user preferences
        prioritized_skills = []
        
        for skill, gap_info in skill_gaps.items():
            priority_score = gap_info["gap_size"]
            
            # Boost priority if skill is in preferred topics
            if skill.lower() in [topic.lower() for topic in user_profile.preferred_topics]:
                priority_score += 1
            
            prioritized_skills.append((skill, priority_score))
        
        # Sort by priority score (descending)
        prioritized_skills.sort(key=lambda x: x[1], reverse=True)
        
        return [skill for skill, _ in prioritized_skills]
    
    def estimate_learning_time(
        self,
        skill_gaps: Dict[str, Dict],
        user_profile: UserProfile
    ) -> int:
        """
        Estimate total learning time needed based on skill gaps.
        
        Args:
            skill_gaps: Analyzed skill gaps
            user_profile: User's profile
            
        Returns:
            Estimated hours needed
        """
        # Base hours per skill level gap
        hours_per_level = 20
        
        total_hours = 0
        for gap_info in skill_gaps.values():
            gap_size = gap_info["gap_size"]
            if gap_size > 0:
                total_hours += gap_size * hours_per_level
        
        # Adjust based on user's time availability
        weeks_needed = total_hours / user_profile.time_availability if user_profile.time_availability > 0 else 0
        
        return total_hours
    
    def assess_readiness(
        self,
        user_profile: UserProfile,
        required_skills: Dict[str, SkillLevel]
    ) -> Dict[str, any]:
        """
        Assess if user is ready to pursue a specific learning goal.
        
        Args:
            user_profile: User's profile
            required_skills: Required skills and their levels
            
        Returns:
            Readiness assessment with recommendations
        """
        skill_gaps = self.analyze_skill_gaps(user_profile, required_skills)
        
        # Count how many skills are at or above required level
        ready_skills = sum(1 for gap in skill_gaps.values() if gap["gap_size"] <= 0)
        total_skills = len(required_skills)
        
        readiness_percentage = (ready_skills / total_skills * 100) if total_skills > 0 else 0
        
        is_ready = readiness_percentage >= 70  # 70% threshold for readiness
        
        return {
            "is_ready": is_ready,
            "readiness_percentage": readiness_percentage,
            "ready_skills": ready_skills,
            "total_skills": total_skills,
            "skill_gaps": skill_gaps,
            "recommendation": self._get_readiness_recommendation(readiness_percentage)
        }
    
    def _get_readiness_recommendation(self, readiness_percentage: float) -> str:
        """Get recommendation based on readiness percentage."""
        if readiness_percentage >= 90:
            return "You're well-prepared! You can start immediately."
        elif readiness_percentage >= 70:
            return "You're ready to start with some foundational review."
        elif readiness_percentage >= 50:
            return "Consider building foundational skills first before proceeding."
        else:
            return "Focus on prerequisite skills before starting this learning path."
