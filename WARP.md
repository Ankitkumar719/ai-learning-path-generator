# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

AI-Powered Personalized Learning Path Generator - an intelligent system that creates personalized learning paths based on user profiles, skill gaps, and learning goals. The system leverages OpenAI or Anthropic APIs for AI-enhanced recommendations and adaptive learning.

## Common Commands

### Setup
```powershell
# Create and activate virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
copy .env.example .env
# Edit .env to add OPENAI_API_KEY or ANTHROPIC_API_KEY
```

### Running the Application
```powershell
# Run the example/demo
python -m src.main
```

### Testing
```powershell
# Run all tests
pytest

# Run with coverage report
pytest --cov=src tests/

# Run specific test file
pytest tests/test_user_profile_analyzer.py

# Run with verbose output
pytest -v
```

### Development
```powershell
# Install development dependencies
pip install -r requirements.txt

# The project uses setuptools - install in editable mode for development
pip install -e .
```

## Architecture

### Core Data Flow
1. **User Profile Analysis** → Identifies skill gaps between current and target skills
2. **Learning Path Generation** → Creates personalized, ordered learning steps
3. **Progress Tracking** → Monitors completion, calculates velocity, generates insights
4. **AI Enhancement (Optional)** → Provides intelligent recommendations and optimizations

### Component Relationships

**UserProfileAnalyzer** is the foundation:
- Analyzes skill gaps by comparing current vs target skill levels
- Uses a skill hierarchy (Beginner=1, Intermediate=2, Advanced=3, Expert=4)
- Recommends learning focus by prioritizing larger gaps and user preferences
- Assesses readiness for learning goals (70% threshold)

**LearningPathGenerator** orchestrates path creation:
- Depends on UserProfileAnalyzer for skill gap analysis
- Filters resources from `resource_database` based on skill level, topic, and learning style
- Matches resources to learning styles (visual→video, auditory→podcast, kinesthetic→project/exercise, reading_writing→article/book)
- Creates ordered LearningPathStep objects with dependencies
- Limits to top 3 resources per skill gap

**ProgressTracker** monitors learning:
- Stores progress history keyed by `{user_id}:{path_id}`
- Calculates completion status, learning velocity (steps/week), and trends
- Compares actual time vs estimated time for efficiency metrics
- Generates insights about consistency and recommendations for improvement

**AIEngine** provides intelligence (optional):
- Supports both OpenAI and Anthropic providers via AIProvider enum
- Initialized with API keys from environment variables
- Can assess skill levels from user responses
- Generates personalized recommendations by ranking resources
- Optimizes paths based on progress feedback (add_easier, add_harder, skip_ahead)
- Produces learning insights from progress data

### Key Design Patterns

**Pydantic Models**: All data structures use Pydantic for validation and serialization (UserProfile, LearningResource, LearningPath, ProgressUpdate, etc.)

**Skill Level Hierarchy**: Consistent numerical mapping across all components enables gap calculation and resource matching.

**Resource Matching**: Multi-criteria filtering considers:
- Topic/skill alignment
- Appropriate difficulty level (current ≤ resource ≤ target + 1)
- Learning style preferences
- Resource ratings

**Progress History**: Time-series data structure enables trend analysis, velocity calculations, and temporal insights.

## Important Conventions

### Environment Variables
- Always check `.env.example` for required variables
- API keys are optional - system works without AI features
- Supported providers: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`

### Skill Levels
Use the SkillLevel enum consistently:
- `BEGINNER` (1)
- `INTERMEDIATE` (2) 
- `ADVANCED` (3)
- `EXPERT` (4)

### Resource Database
The `LearningPathGenerator` requires a `resource_database` parameter. In production, this would be populated from a database or API. For testing/development, use `create_sample_resources()` from `src/main.py`.

### Time Units
- All durations in models are in **minutes**
- User `time_availability` is in **hours per week**
- Convert appropriately when displaying or calculating

### Progress Tracking Keys
Progress is stored using composite keys: `f"{user_id}:{path_id}"`

## Testing Strategy

Tests are located in `tests/` directory. Currently implemented:
- `test_user_profile_analyzer.py` - Tests skill gap analysis, recommendations, time estimation

When adding tests:
- Use pytest fixtures for common test data (user profiles, resources)
- Mock AI API calls to avoid rate limits and costs
- Test edge cases: empty skills, invalid levels, missing resources
- Verify time calculations match specifications

## Dependencies

**Core ML/AI**:
- `openai>=1.0.0` - OpenAI API client
- `anthropic>=0.8.0` - Anthropic API client
- `torch>=2.1.0` - PyTorch for potential ML models
- `transformers>=4.35.0` - Hugging Face transformers

**Data Processing**:
- `pydantic>=2.5.0` - Data validation and serialization
- `python-dotenv>=1.0.0` - Environment variable management
- `pandas>=2.0.0`, `numpy>=1.24.0` - Data manipulation

**API Framework (Future)**:
- `fastapi>=0.104.0`, `uvicorn>=0.24.0` - API server (planned feature)

**Database**:
- `sqlalchemy>=2.0.0`, `alembic>=1.12.0` - Database ORM and migrations (planned)

## Future Roadmap
- Web interface for path visualization
- Integration with learning platforms (Coursera, Udemy)
- Advanced analytics dashboard
- Collaborative learning paths
- Multi-language support
