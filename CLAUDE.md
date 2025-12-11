# MasteryOS Core Package

**Type:** Python Package  
**Purpose:** Core reusable package providing shared utilities, models, and infrastructure for all MasteryOS expert instances  
**Team Size:** 3 developers  
**Dependencies:** None (this is the foundation)  
**Status:** Active Development

## Quick Navigation

### 🎯 Start Here
- **New to MasteryOS Core?** → [Architecture Overview](#architecture-overview)
- **Setting up development?** → [Development Setup](#development-setup)
- **Adding new functionality?** → [Development Workflows](#development-workflows)
- **Deploying to PyPI?** → [Package Publishing](#package-publishing)

### 📁 Key Directories
```
masteryos-core/
├── masteryos_core/          # Main package code
│   ├── auth/                # Authentication utilities
│   ├── database/            # Database models and utilities
│   ├── config/              # Configuration management
│   ├── utils/               # Shared utility functions
│   └── models/              # Shared data models
├── tests/                   # Test suite
├── docs/                    # Documentation
└── pyproject.toml           # Package configuration
```

### 🔥 Critical Files
- `pyproject.toml` - Package metadata and dependencies
- `masteryos_core/__init__.py` - Package exports and version
- `masteryos_core/config/settings.py` - Configuration schemas
- `masteryos_core/database/base.py` - Database base classes
- `tests/conftest.py` - Test fixtures and configuration

## Architecture Overview

### Purpose
MasteryOS Core is the foundation package that provides:
- **Shared Models** - Common data structures used across all expert instances
- **Database Utilities** - Base classes and helpers for multi-tenant architecture
- **Authentication** - Credential vault and auth management systems
- **Configuration** - Environment-aware settings management
- **Common Utils** - Reusable functions for logging, validation, error handling

### Design Principles
1. **Zero Business Logic** - Contains only infrastructure and utilities
2. **Backwards Compatible** - Version updates never break existing expert instances
3. **Minimal Dependencies** - Keep package lightweight and fast
4. **Well Tested** - 80%+ test coverage requirement
5. **Type Safe** - Full type hints throughout

### Multi-Tenant Architecture
This package supports the container-per-tenant model:
- Each expert instance runs in isolated container
- Shared core package installed via pip
- Expert-specific logic lives in master templates
- Clean separation enables independent expert business sales

## Development Setup

### Prerequisites
```bash
# Python 3.11+ required
python --version

# Poetry for dependency management (recommended)
pip install poetry

# Or use pip with virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/masteryos-core.git
cd masteryos-core

# Install with Poetry (recommended)
poetry install

# Or install with pip in editable mode
pip install -e ".[dev]"
```

### Verify Installation
```bash
# Run tests to verify setup
pytest

# Check code quality
ruff check .
mypy masteryos_core

# Run all pre-commit checks
pre-commit run --all-files
```

## Development Workflows

### Adding New Functionality

1. **Create Feature Branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Implement Changes**
- Add code to appropriate module in `masteryos_core/`
- Include type hints for all functions and classes
- Add docstrings following Google style

3. **Write Tests**
```bash
# Create test file in tests/
# Follow naming: test_<module_name>.py
pytest tests/test_your_feature.py -v
```

4. **Update Documentation**
- Add/update docstrings
- Update this CLAUDE.md if architecture changes
- Add usage examples

5. **Quality Checks**
```bash
# Format code
ruff format .

# Check for issues
ruff check .

# Type checking
mypy masteryos_core

# Run all tests
pytest --cov=masteryos_core
```

6. **Commit and Push**
```bash
git add .
git commit -m "feat: description of your feature"
git push origin feature/your-feature-name
```

### Working with Database Models

Example: Adding a new shared model

```python
# masteryos_core/models/expert.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ExpertProfile(BaseModel):
    """Shared expert profile model used across all instances."""
    
    expert_id: str = Field(..., description="Unique expert identifier")
    name: str = Field(..., min_length=1, max_length=100)
    domain: str = Field(..., description="Expert's domain (e.g., 'newsletter-growth')")
    status: str = Field(default="active", pattern="^(active|inactive|beta)$")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    config: Optional[dict] = Field(default=None)
    
    class Config:
        json_schema_extra = {
            "example": {
                "expert_id": "brad-himel-001",
                "name": "Brad Himel",
                "domain": "newsletter-growth",
                "status": "beta"
            }
        }
```

### Working with Configuration

Example: Adding new config section

```python
# masteryos_core/config/settings.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class DatabaseConfig(BaseSettings):
    """Database configuration with environment variable support."""
    
    model_config = SettingsConfigDict(
        env_prefix="DB_",
        env_file=".env",
        case_sensitive=False
    )
    
    host: str = "localhost"
    port: int = 5432
    database: str = "masteryos"
    username: str
    password: str
    pool_size: int = 10
    
    @property
    def url(self) -> str:
        """Generate database URL."""
        return f"postgresql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"

# Usage in expert instances:
# from masteryos_core.config import DatabaseConfig
# db_config = DatabaseConfig()
# print(db_config.url)
```

### Adding Utility Functions

Example: Adding validation utility

```python
# masteryos_core/utils/validation.py
from typing import Any, TypeVar
from pydantic import BaseModel, ValidationError

T = TypeVar('T', bound=BaseModel)

def validate_data(data: dict[str, Any], model: type[T]) -> T:
    """
    Validate data against Pydantic model.
    
    Args:
        data: Dictionary to validate
        model: Pydantic model class
        
    Returns:
        Validated model instance
        
    Raises:
        ValueError: If validation fails with clear error message
        
    Example:
        >>> from masteryos_core.models import ExpertProfile
        >>> data = {"expert_id": "test-001", "name": "Test Expert", "domain": "testing"}
        >>> profile = validate_data(data, ExpertProfile)
    """
    try:
        return model.model_validate(data)
    except ValidationError as e:
        errors = [f"{err['loc'][0]}: {err['msg']}" for err in e.errors()]
        raise ValueError(f"Validation failed: {', '.join(errors)}") from e
```

## Testing Guidelines

### Test Structure
```bash
tests/
├── conftest.py              # Shared fixtures
├── test_auth/               # Auth module tests
├── test_database/           # Database tests
├── test_models/             # Model validation tests
└── test_utils/              # Utility function tests
```

### Writing Tests

```python
# tests/test_models/test_expert.py
import pytest
from datetime import datetime
from masteryos_core.models import ExpertProfile

def test_expert_profile_creation():
    """Test basic expert profile creation."""
    profile = ExpertProfile(
        expert_id="test-001",
        name="Test Expert",
        domain="testing"
    )
    assert profile.expert_id == "test-001"
    assert profile.status == "active"  # Default value
    assert isinstance(profile.created_at, datetime)

def test_expert_profile_validation_error():
    """Test validation catches invalid data."""
    with pytest.raises(ValueError, match="name"):
        ExpertProfile(
            expert_id="test-001",
            name="",  # Too short
            domain="testing"
        )

@pytest.mark.parametrize("status", ["active", "inactive", "beta"])
def test_expert_profile_valid_statuses(status):
    """Test all valid status values."""
    profile = ExpertProfile(
        expert_id="test-001",
        name="Test Expert",
        domain="testing",
        status=status
    )
    assert profile.status == status
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=masteryos_core --cov-report=html

# Run specific test file
pytest tests/test_models/test_expert.py

# Run with verbose output
pytest -v

# Run and stop at first failure
pytest -x

# Run only tests matching pattern
pytest -k "expert"
```

## Package Publishing

### Version Management

Update version in `pyproject.toml`:
```toml
[tool.poetry]
name = "masteryos-core"
version = "0.2.0"  # Semantic versioning: MAJOR.MINOR.PATCH
```

### Publishing to PyPI

```bash
# 1. Ensure all tests pass
pytest

# 2. Update version number in pyproject.toml

# 3. Build package
poetry build

# 4. Test in local expert instance
cd ../masteryos-master-backend
pip install ../masteryos-core/dist/masteryos_core-0.2.0-py3-none-any.whl

# 5. Publish to PyPI (production)
poetry publish

# 6. Tag release in git
git tag v0.2.0
git push origin v0.2.0
```

### Post-Publication Checklist
- [ ] Test installation: `pip install masteryos-core==0.2.0`
- [ ] Update master backend to use new version
- [ ] Update master frontend if API changes
- [ ] Document breaking changes in CHANGELOG.md
- [ ] Notify team of new version

## Integration with Expert Instances

### In Master Backend Template

```python
# requirements.txt or pyproject.toml
masteryos-core==0.2.0  # Pin specific version

# In expert backend code
from masteryos_core.config import DatabaseConfig
from masteryos_core.models import ExpertProfile
from masteryos_core.utils import validate_data

# Use core functionality
db_config = DatabaseConfig()
expert = ExpertProfile(
    expert_id="brad-himel-001",
    name="Brad Himel",
    domain="newsletter-growth"
)
```

### Version Compatibility

- **Patch updates (0.2.0 → 0.2.1)**: Bug fixes, safe to auto-update
- **Minor updates (0.2.0 → 0.3.0)**: New features, backwards compatible
- **Major updates (0.2.0 → 1.0.0)**: Breaking changes, requires migration

## Common Issues & Solutions

### Import Errors
```bash
# Problem: Cannot import masteryos_core
# Solution: Install in editable mode
pip install -e .

# Or reinstall
pip uninstall masteryos-core
pip install -e ".[dev]"
```

### Test Failures
```bash
# Problem: Tests failing after pulling changes
# Solution: Update dependencies
poetry install
# or
pip install -e ".[dev]"
```

### Type Checking Errors
```bash
# Problem: mypy showing errors
# Solution: Update type stubs
pip install types-requests types-PyYAML
mypy masteryos_core --install-types
```

## Best Practices

### Code Quality
1. **Always add type hints** - `def func(name: str) -> dict[str, Any]:`
2. **Write docstrings** - Google style for all public functions
3. **Keep functions small** - One clear responsibility per function
4. **Use Pydantic for validation** - Never manual dict validation
5. **Test edge cases** - Not just happy path

### Package Design
1. **Minimize dependencies** - Only add if truly necessary
2. **Keep it general** - No expert-specific business logic
3. **Version carefully** - Breaking changes require major version bump
4. **Document everything** - Future you will thank you
5. **Think multi-tenant** - Every feature must work across all experts

### Git Workflow
1. **Small commits** - One logical change per commit
2. **Descriptive messages** - "feat: add credential vault model"
3. **Feature branches** - Never commit directly to main
4. **Pull request reviews** - At least one approval required
5. **Keep main stable** - All tests must pass before merge

## Team Coordination

### Development Team
- **Jason** - Architecture and core infrastructure
- **Sumit** - Backend integration and database systems
- **Lee** - Frontend integration needs

### Communication
- **New features** - Discuss in team chat before implementing
- **Breaking changes** - Require team approval and migration plan
- **Bug fixes** - Can merge quickly but notify team
- **Version updates** - Coordinate update across all expert instances

## Next Steps

After setup:
1. Review existing models in `masteryos_core/models/`
2. Understand configuration system in `masteryos_core/config/`
3. Check test examples in `tests/`
4. Try adding a simple utility function
5. Run full test suite and ensure everything passes

## Additional Resources

- **API Documentation**: Run `pdoc masteryos_core` for auto-generated docs
- **Type Checking**: `mypy masteryos_core --strict`
- **Code Coverage**: `pytest --cov=masteryos_core --cov-report=html`
- **Package Stats**: `poetry show` to see all dependencies

---

**Last Updated**: 2024-12-11  
**Current Version**: 0.1.0  
**Python Version**: 3.11+  
**License**: Proprietary (MasteryMade)
