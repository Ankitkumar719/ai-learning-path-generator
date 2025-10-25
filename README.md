# AI-Powered Personalized Learning Path Generator

An intelligent system that creates personalized learning paths based on user profiles, skill gaps, and learning goals. Powered by AI to provide adaptive recommendations and progress tracking.

## Features

- 🎯 **Personalized Learning Paths**: Generate custom learning paths based on individual skills and goals
- 🤖 **AI-Powered Recommendations**: Leverage OpenAI or Anthropic APIs for intelligent content suggestions
- 📊 **Skill Gap Analysis**: Identify knowledge gaps and prioritize learning objectives
- 📈 **Progress Tracking**: Monitor learning velocity, completion rates, and engagement metrics
- 🔄 **Adaptive Learning**: Adjust paths dynamically based on user performance and feedback
- 💡 **Smart Insights**: Get AI-generated insights and recommendations to optimize learning
- 🎨 **Learning Style Support**: Customize content based on visual, auditory, kinesthetic, or reading/writing preferences

## Architecture

```
src/
├── models.py                    # Data models (UserProfile, LearningPath, etc.)
├── user_profile_analyzer.py     # Skill gap analysis and readiness assessment
├── learning_path_generator.py   # Core path generation engine
├── progress_tracker.py          # Progress tracking and analytics
├── ai_engine.py                 # AI integration (OpenAI/Anthropic)
└── main.py                      # Example usage and CLI
```

## Installation

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/ai-learning-path-generator.git
cd ai-learning-path-generator
```

2. Create a virtual environment:
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Unix/MacOS
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Copy the example environment file
copy .env.example .env

# Edit .env and add your API keys
# OPENAI_API_KEY=your_key_here
# or
# ANTHROPIC_API_KEY=your_key_here
```

## Quick Start

### Basic Usage

```python
from src.models import UserProfile, SkillLevel
from src.learning_path_generator import LearningPathGenerator
from src.user_profile_analyzer import UserProfileAnalyzer

# Create a user profile
user = UserProfile(
    user_id="user123",
    name="Alice",
    email="alice@example.com",
    current_skills={"Python": SkillLevel.BEGINNER},
    learning_goals=["Become a Data Scientist"],
    learning_style="visual",
    time_availability=10  # hours per week
)

# Define target skills
target_skills = {
    "Python": SkillLevel.ADVANCED,
    "Machine Learning": SkillLevel.INTERMEDIATE,
    "Statistics": SkillLevel.INTERMEDIATE
}

# Analyze skill gaps
analyzer = UserProfileAnalyzer()
skill_gaps = analyzer.analyze_skill_gaps(user, target_skills)

# Generate learning path
generator = LearningPathGenerator(resource_database=your_resources)
learning_path = generator.generate_path(
    user_profile=user,
    goal="Become a Data Scientist",
    target_skills=target_skills
)

print(f"Generated {len(learning_path.steps)} learning steps")
print(f"Estimated duration: {learning_path.total_duration / 60} hours")
```

### Running the Example

```bash
python -m src.main
```

This will run a complete example demonstrating:
- User profile creation
- Skill gap analysis
- Learning path generation
- Progress tracking
- AI-enhanced features (if API keys are configured)

## Core Components

### 1. User Profile Analyzer

Analyzes user profiles to identify skill gaps and learning readiness:

```python
from src.user_profile_analyzer import UserProfileAnalyzer

analyzer = UserProfileAnalyzer()

# Analyze skill gaps
gaps = analyzer.analyze_skill_gaps(user_profile, target_skills)

# Get learning focus recommendations
priorities = analyzer.recommend_learning_focus(user_profile, gaps)

# Estimate learning time
hours = analyzer.estimate_learning_time(gaps, user_profile)

# Assess readiness for a goal
readiness = analyzer.assess_readiness(user_profile, required_skills)
```

### 2. Learning Path Generator

Creates personalized, structured learning paths:

```python
from src.learning_path_generator import LearningPathGenerator

generator = LearningPathGenerator(resource_database=resources)

# Generate a new path
path = generator.generate_path(user_profile, goal, target_skills)

# Adapt existing path based on progress
adapted_path = generator.adapt_path(path, completed_steps, feedback)
```

### 3. Progress Tracker

Tracks and analyzes learning progress:

```python
from src.progress_tracker import ProgressTracker
from src.models import ProgressUpdate

tracker = ProgressTracker()

# Record progress
update = ProgressUpdate(
    user_id=user_id,
    path_id=path_id,
    step_number=1,
    completed=True,
    time_spent=120
)
tracker.record_progress(update)

# Get completion status
status = tracker.get_completion_status(user_id, path_id, learning_path)

# Get learning velocity
velocity = tracker.get_learning_velocity(user_id, path_id, days=7)

# Get insights and recommendations
insights = tracker.get_insights(user_id, path_id, learning_path)
```

### 4. AI Engine

Integrates AI for intelligent recommendations:

```python
from src.ai_engine import AIEngine, AIProvider

# Initialize with OpenAI
ai = AIEngine(provider=AIProvider.OPENAI)

# Assess skill level
assessment = ai.assess_skill_level(user_profile, "Python", responses)

# Get personalized recommendations
recommendations = ai.generate_personalized_recommendations(
    user_profile, available_resources, goal
)

# Optimize learning path
optimized = ai.optimize_learning_path(current_path, progress, user_profile)

# Generate insights
insights = ai.generate_learning_insights(user_profile, progress_data)
```

## Data Models

### UserProfile
- User ID, name, email
- Current skills (skill → level mapping)
- Learning goals
- Learning style preference
- Time availability
- Preferred topics
- Completed courses

### LearningResource
- Resource ID, title, description
- Resource type (video, course, article, etc.)
- Topic and skill level
- Estimated duration
- Prerequisites
- URL, rating, tags

### LearningPath
- Path ID and user ID
- Goal description
- Ordered list of learning steps
- Total duration
- Difficulty level
- Completion percentage

### ProgressUpdate
- User and path IDs
- Step number
- Completion status
- Time spent
- Notes and timestamp

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# AI API Keys (choose one or both)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Database Configuration
DATABASE_URL=sqlite:///./learningpath.db

# Application Settings
APP_ENV=development
DEBUG=True
LOG_LEVEL=INFO

# Server Configuration
HOST=0.0.0.0
PORT=8000
```

## Testing

Run tests with pytest:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_learning_path_generator.py
```

## Development

### Project Structure

```
ai-learning-path-generator/
├── src/                      # Source code
│   ├── __init__.py
│   ├── models.py             # Data models
│   ├── user_profile_analyzer.py
│   ├── learning_path_generator.py
│   ├── progress_tracker.py
│   ├── ai_engine.py
│   └── main.py
├── tests/                    # Test files
├── docs/                     # Documentation
├── data/                     # Data files
├── models/                   # Saved ML models
├── requirements.txt          # Dependencies
├── setup.py                  # Package setup
├── .env.example              # Environment template
├── .gitignore
└── README.md
```

### Adding New Features

1. Define data models in `src/models.py`
2. Implement business logic in appropriate modules
3. Add tests in `tests/`
4. Update documentation

## Use Cases

### 1. Corporate Training
- Onboard new employees with personalized skill development paths
- Upskill existing teams based on role requirements
- Track team learning progress and identify gaps

### 2. Educational Institutions
- Create custom curricula for students
- Adapt learning paths based on student performance
- Provide data-driven insights to educators

### 3. Self-Directed Learning
- Build personalized learning roadmaps
- Track progress toward career goals
- Get AI-powered recommendations for next steps

## API Integration (Future)

The system can be exposed as a REST API using FastAPI:

```python
from fastapi import FastAPI
from src.learning_path_generator import LearningPathGenerator

app = FastAPI()

@app.post("/generate-path")
async def generate_path(user_profile: UserProfile, target_skills: dict):
    generator = LearningPathGenerator()
    path = generator.generate_path(user_profile, "goal", target_skills)
    return path
```

## Performance Considerations

- **Caching**: Cache AI responses to reduce API calls and costs
- **Batch Processing**: Process multiple users' paths in batches
- **Database**: Use PostgreSQL for production instead of SQLite
- **Async**: Use async/await for I/O operations

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- OpenAI and Anthropic for AI capabilities
- FastAPI for potential API framework
- The open-source community

## Support

For questions or issues:
- Open an issue on GitHub
- Contact: your.email@example.com

## Roadmap

- [ ] Web interface for path visualization
- [ ] Mobile app for progress tracking
- [ ] Integration with learning platforms (Coursera, Udemy, etc.)
- [ ] Collaborative learning paths
- [ ] Gamification features
- [ ] Advanced analytics dashboard
- [ ] Multi-language support
- [ ] Offline mode

---

**Built with ❤️ for learners everywhere**
