"""Progress tracking and analytics for learning paths."""

from typing import List, Dict, Optional
from datetime import datetime, timedelta
from collections import defaultdict

from src.models import LearningPath, ProgressUpdate, UserProfile


class ProgressTracker:
    """Tracks and analyzes user progress through learning paths."""
    
    def __init__(self):
        """Initialize the progress tracker."""
        self.progress_history: Dict[str, List[ProgressUpdate]] = defaultdict(list)
    
    def record_progress(self, progress_update: ProgressUpdate) -> None:
        """
        Record a progress update.
        
        Args:
            progress_update: Progress update to record
        """
        key = f"{progress_update.user_id}:{progress_update.path_id}"
        self.progress_history[key].append(progress_update)
    
    def get_completion_status(
        self,
        user_id: str,
        path_id: str,
        learning_path: LearningPath
    ) -> Dict:
        """
        Get detailed completion status for a learning path.
        
        Args:
            user_id: User ID
            path_id: Learning path ID
            learning_path: The learning path
            
        Returns:
            Completion status dictionary
        """
        key = f"{user_id}:{path_id}"
        updates = self.progress_history.get(key, [])
        
        completed_steps = [u.step_number for u in updates if u.completed]
        total_steps = len(learning_path.steps)
        completed_count = len(set(completed_steps))
        
        total_time_spent = sum(u.time_spent for u in updates)
        estimated_time = learning_path.total_duration
        
        return {
            "user_id": user_id,
            "path_id": path_id,
            "completed_steps": completed_count,
            "total_steps": total_steps,
            "completion_percentage": (completed_count / total_steps * 100) if total_steps > 0 else 0,
            "time_spent_minutes": total_time_spent,
            "estimated_time_minutes": estimated_time,
            "time_efficiency": (estimated_time / total_time_spent * 100) if total_time_spent > 0 else 0,
            "is_complete": completed_count == total_steps,
            "last_activity": updates[-1].timestamp if updates else None
        }
    
    def get_learning_velocity(
        self,
        user_id: str,
        path_id: str,
        days: int = 7
    ) -> Dict:
        """
        Calculate learning velocity (steps per week).
        
        Args:
            user_id: User ID
            path_id: Learning path ID
            days: Number of days to analyze
            
        Returns:
            Learning velocity metrics
        """
        key = f"{user_id}:{path_id}"
        updates = self.progress_history.get(key, [])
        
        if not updates:
            return {
                "steps_per_week": 0,
                "minutes_per_week": 0,
                "trend": "no_data"
            }
        
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        recent_updates = [u for u in updates if u.timestamp >= cutoff_date]
        
        completed_steps = len([u for u in recent_updates if u.completed])
        total_time = sum(u.time_spent for u in recent_updates)
        
        # Normalize to per week
        weeks = days / 7
        steps_per_week = completed_steps / weeks if weeks > 0 else 0
        minutes_per_week = total_time / weeks if weeks > 0 else 0
        
        # Determine trend
        trend = self._calculate_trend(updates, days)
        
        return {
            "steps_per_week": round(steps_per_week, 2),
            "minutes_per_week": round(minutes_per_week, 2),
            "trend": trend,
            "active_days": len(set(u.timestamp.date() for u in recent_updates))
        }
    
    def _calculate_trend(self, updates: List[ProgressUpdate], days: int) -> str:
        """Calculate if learning velocity is improving or declining."""
        if len(updates) < 4:
            return "insufficient_data"
        
        mid_point = datetime.utcnow() - timedelta(days=days/2)
        
        first_half = [u for u in updates if u.timestamp < mid_point]
        second_half = [u for u in updates if u.timestamp >= mid_point]
        
        if not first_half or not second_half:
            return "stable"
        
        first_half_rate = len([u for u in first_half if u.completed]) / len(first_half)
        second_half_rate = len([u for u in second_half if u.completed]) / len(second_half)
        
        if second_half_rate > first_half_rate * 1.2:
            return "improving"
        elif second_half_rate < first_half_rate * 0.8:
            return "declining"
        else:
            return "stable"
    
    def get_insights(
        self,
        user_id: str,
        path_id: str,
        learning_path: LearningPath
    ) -> Dict:
        """
        Generate insights about user's learning progress.
        
        Args:
            user_id: User ID
            path_id: Learning path ID
            learning_path: The learning path
            
        Returns:
            Insights and recommendations
        """
        key = f"{user_id}:{path_id}"
        updates = self.progress_history.get(key, [])
        
        if not updates:
            return {
                "insights": ["Start your learning journey to get personalized insights!"],
                "recommendations": ["Begin with step 1 to build foundational knowledge."]
            }
        
        insights = []
        recommendations = []
        
        # Analyze consistency
        if updates:
            dates = [u.timestamp.date() for u in updates]
            unique_days = len(set(dates))
            if unique_days >= 5:
                insights.append("Great consistency! You're learning regularly.")
            elif unique_days >= 3:
                insights.append("Good progress. Try to maintain consistency.")
            else:
                insights.append("Learning is sporadic. Regular practice helps retention.")
                recommendations.append("Try to dedicate specific times for learning each week.")
        
        # Analyze completion rate
        completed = [u for u in updates if u.completed]
        if completed:
            avg_time = sum(u.time_spent for u in completed) / len(completed)
            insights.append(f"Average {round(avg_time)} minutes per completed step.")
            
            # Compare to estimates
            for step in learning_path.steps:
                step_updates = [u for u in completed if u.step_number == step.step_number]
                if step_updates:
                    actual_time = sum(u.time_spent for u in step_updates)
                    if actual_time > step.estimated_completion_time * 1.5:
                        recommendations.append(
                            f"Step {step.step_number} took longer than expected. "
                            "Consider reviewing prerequisites or seeking additional resources."
                        )
        
        # Check for stalled progress
        if updates:
            last_update = max(updates, key=lambda u: u.timestamp)
            days_since_last = (datetime.utcnow() - last_update.timestamp).days
            
            if days_since_last > 14:
                insights.append("You haven't been active recently.")
                recommendations.append("Resume learning to maintain momentum and retention.")
            elif days_since_last > 7:
                recommendations.append("Keep up the momentum! Try to complete another step this week.")
        
        return {
            "insights": insights,
            "recommendations": recommendations
        }
    
    def get_user_statistics(self, user_id: str) -> Dict:
        """
        Get overall statistics across all learning paths for a user.
        
        Args:
            user_id: User ID
            
        Returns:
            Overall statistics
        """
        user_updates = []
        user_paths = set()
        
        for key, updates in self.progress_history.items():
            if key.startswith(f"{user_id}:"):
                user_updates.extend(updates)
                user_paths.add(key.split(":")[1])
        
        if not user_updates:
            return {
                "total_paths": 0,
                "total_steps_completed": 0,
                "total_time_spent": 0,
                "average_session_length": 0
            }
        
        completed_steps = [u for u in user_updates if u.completed]
        total_time = sum(u.time_spent for u in user_updates)
        
        return {
            "total_paths": len(user_paths),
            "total_steps_completed": len(completed_steps),
            "total_time_spent_minutes": total_time,
            "total_time_spent_hours": round(total_time / 60, 1),
            "average_session_length": round(total_time / len(user_updates)) if user_updates else 0,
            "learning_streak_days": self._calculate_streak(user_updates)
        }
    
    def _calculate_streak(self, updates: List[ProgressUpdate]) -> int:
        """Calculate current learning streak in days."""
        if not updates:
            return 0
        
        dates = sorted(set(u.timestamp.date() for u in updates), reverse=True)
        
        streak = 0
        expected_date = datetime.utcnow().date()
        
        for date in dates:
            if date == expected_date or date == expected_date - timedelta(days=1):
                streak += 1
                expected_date = date - timedelta(days=1)
            else:
                break
        
        return streak
