"""AI integration for intelligent learning path recommendations."""

import os
from typing import List, Dict, Optional
from enum import Enum

from src.models import UserProfile, SkillLevel, LearningResource, SkillAssessment


class AIProvider(str, Enum):
    """Supported AI providers."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"


class AIEngine:
    """AI-powered engine for intelligent learning recommendations."""
    
    def __init__(self, provider: AIProvider = AIProvider.OPENAI):
        """
        Initialize AI engine.
        
        Args:
            provider: AI provider to use
        """
        self.provider = provider
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize the AI client based on provider."""
        if self.provider == AIProvider.OPENAI:
            try:
                import openai
                self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            except ImportError:
                raise ImportError("OpenAI package not installed. Run: pip install openai")
        elif self.provider == AIProvider.ANTHROPIC:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
            except ImportError:
                raise ImportError("Anthropic package not installed. Run: pip install anthropic")
    
    def assess_skill_level(
        self,
        user_profile: UserProfile,
        skill: str,
        user_responses: Optional[Dict] = None
    ) -> SkillAssessment:
        """
        Use AI to assess user's skill level in a specific area.
        
        Args:
            user_profile: User's profile
            skill: Skill to assess
            user_responses: Optional quiz/test responses
            
        Returns:
            Skill assessment
        """
        # Build context for AI
        context = self._build_skill_context(user_profile, skill, user_responses)
        
        # Get AI assessment
        assessment_text = self._query_ai(
            prompt=f"Assess the user's skill level in {skill} based on this context: {context}. "
                   "Provide: level (beginner/intermediate/advanced/expert), "
                   "confidence score (0-1), strengths, weaknesses, and recommendations.",
            max_tokens=500
        )
        
        # Parse AI response (simplified - in production, use structured output)
        assessed_level = self._parse_skill_level(assessment_text)
        
        return SkillAssessment(
            user_id=user_profile.user_id,
            skill=skill,
            assessed_level=assessed_level,
            confidence_score=0.75,  # Would parse from AI response
            strengths=["Identified from AI response"],
            weaknesses=["Identified from AI response"],
            recommended_focus=["Focus areas from AI"]
        )
    
    def generate_personalized_recommendations(
        self,
        user_profile: UserProfile,
        available_resources: List[LearningResource],
        goal: str
    ) -> List[LearningResource]:
        """
        Use AI to generate personalized resource recommendations.
        
        Args:
            user_profile: User's profile
            available_resources: Available learning resources
            goal: User's learning goal
            
        Returns:
            Ranked list of recommended resources
        """
        # Create context about user
        user_context = {
            "skills": user_profile.current_skills,
            "goals": user_profile.learning_goals,
            "learning_style": user_profile.learning_style,
            "time_availability": user_profile.time_availability
        }
        
        # Create resource summaries
        resource_summaries = [
            f"{i}: {r.title} - {r.resource_type} - {r.skill_level} - {r.topic}"
            for i, r in enumerate(available_resources)
        ]
        
        prompt = f"""Given this user profile: {user_context}
        And their goal: {goal}
        
        Rank these learning resources by relevance (return indices only, comma-separated):
        {chr(10).join(resource_summaries)}
        """
        
        response = self._query_ai(prompt, max_tokens=100)
        
        # Parse indices from response
        try:
            indices = [int(x.strip()) for x in response.split(",") if x.strip().isdigit()]
            recommended = [available_resources[i] for i in indices if i < len(available_resources)]
            return recommended[:10]  # Top 10
        except:
            # Fallback to simple filtering
            return available_resources[:10]
    
    def optimize_learning_path(
        self,
        current_path: List[LearningResource],
        user_progress: Dict,
        user_profile: UserProfile
    ) -> List[LearningResource]:
        """
        Use AI to optimize an existing learning path based on progress.
        
        Args:
            current_path: Current learning path
            user_progress: User's progress data
            user_profile: User's profile
            
        Returns:
            Optimized learning path
        """
        progress_summary = {
            "completed_steps": user_progress.get("completed_steps", 0),
            "time_spent": user_progress.get("time_spent", 0),
            "difficulty_feedback": user_progress.get("difficulty", "appropriate")
        }
        
        prompt = f"""A user with profile {user_profile.learning_style} has this progress: {progress_summary}
        
        Current path has {len(current_path)} resources.
        Should the path be adjusted? Suggest: keep, add_easier, add_harder, or skip_ahead.
        """
        
        response = self._query_ai(prompt, max_tokens=200)
        
        # Simple response parsing - in production, use structured output
        if "add_easier" in response.lower():
            # Could insert additional beginner resources
            pass
        elif "skip_ahead" in response.lower():
            # Could remove some beginner resources
            current_path = current_path[1:]  # Skip first resource
        
        return current_path
    
    def generate_learning_insights(
        self,
        user_profile: UserProfile,
        progress_data: Dict
    ) -> Dict[str, List[str]]:
        """
        Generate AI-powered insights about learning progress.
        
        Args:
            user_profile: User's profile
            progress_data: Progress statistics
            
        Returns:
            Dictionary with insights and recommendations
        """
        prompt = f"""Analyze this learning data:
        User: {user_profile.name}
        Progress: {progress_data}
        
        Provide:
        1. 3 key insights about their learning pattern
        2. 3 actionable recommendations to improve
        """
        
        response = self._query_ai(prompt, max_tokens=300)
        
        # Parse response (simplified)
        lines = response.strip().split("\n")
        insights = [line for line in lines if line.strip() and "insight" in line.lower()][:3]
        recommendations = [line for line in lines if line.strip() and "recommend" in line.lower()][:3]
        
        return {
            "insights": insights or ["Keep up the great work!"],
            "recommendations": recommendations or ["Continue with your current pace."]
        }
    
    def _query_ai(self, prompt: str, max_tokens: int = 500) -> str:
        """
        Query the AI provider.
        
        Args:
            prompt: Prompt to send
            max_tokens: Maximum tokens in response
            
        Returns:
            AI response text
        """
        try:
            if self.provider == AIProvider.OPENAI:
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are an expert learning path advisor."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=max_tokens,
                    temperature=0.7
                )
                return response.choices[0].message.content
            
            elif self.provider == AIProvider.ANTHROPIC:
                response = self.client.messages.create(
                    model="claude-3-sonnet-20240229",
                    max_tokens=max_tokens,
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                return response.content[0].text
        
        except Exception as e:
            print(f"AI query failed: {e}")
            return "Unable to generate AI response at this time."
    
    def _build_skill_context(
        self,
        user_profile: UserProfile,
        skill: str,
        user_responses: Optional[Dict]
    ) -> str:
        """Build context string for skill assessment."""
        context_parts = [
            f"Current skill level: {user_profile.current_skills.get(skill, 'unknown')}",
            f"Completed courses: {', '.join(user_profile.completed_courses)}"
        ]
        
        if user_responses:
            context_parts.append(f"Assessment responses: {user_responses}")
        
        return " | ".join(context_parts)
    
    def _parse_skill_level(self, assessment_text: str) -> SkillLevel:
        """Parse skill level from AI assessment text."""
        text_lower = assessment_text.lower()
        
        if "expert" in text_lower:
            return SkillLevel.EXPERT
        elif "advanced" in text_lower:
            return SkillLevel.ADVANCED
        elif "intermediate" in text_lower:
            return SkillLevel.INTERMEDIATE
        else:
            return SkillLevel.BEGINNER
