# Contributing Guide

## Getting Started

### Prerequisites

- Python 3.11+
- Git
- PostgreSQL 15+
- Redis 7+

### Initial Setup

1. **Fork and clone repository**

```bash
git clone <your-fork-url>
cd rest-python-backend-boilerplate
```

1. **Setup development environment**

```bash
make setup
```

This will:

- Install dependencies
- Setup pre-commit hooks
- Configure commit template

1. **Create environment file**

```bash
cp .env.example .env
# Edit .env with your local configuration
```

1. **Start services**

```bash
docker-compose up -d db redis
```

1. **Run migrations**

```bash
make migrate
```

## Development Workflow

### 1. Create Issue

- Use appropriate issue template
- Provide clear description
- Add labels
- Link related issues

### 2. Create Branch

```bash
git checkout develop
git pull origin develop
git checkout -b feature/123-feature-name
```

Branch naming:

- `feature/123-description` - New features
- `bugfix/123-description` - Bug fixes
- `hotfix/123-description` - Urgent fixes
- `docs/123-description` - Documentation

### 3. Development

#### Code Style

- Follow PEP 8
- Use type hints
- Write docstrings
- Keep functions small
- Use meaningful names

#### Pre-commit Hooks

Pre-commit hooks run automatically on `git commit`:

- Code formatting (Black, isort)
- Linting (Ruff)
- Type checking (MyPy)
- Security checks (Bandit)
- Test coverage (minimum 70%)

Run manually:

```bash
make pre-commit
```

Skip hooks (not recommended):

```bash
git commit --no-verify
```

#### Writing Tests

Always write tests for new features:

```python
# tests/unit/test_feature.py
import pytest

def test_feature():
    """Test feature description."""
    # Arrange
    input_data = {...}

    # Act
    result = my_function(input_data)

    # Assert
    assert result == expected_output
```

Run tests:

```bash
make test                    # All tests
pytest tests/unit/ -v       # Unit tests only
pytest -k test_feature      # Specific test
```

#### Code Coverage

Minimum coverage: 70%

Check coverage:

```bash
pytest --cov=app --cov-report=html
# Open htmlcov/index.html
```

### 4. Commit Changes

Use conventional commit format:

```bash
git add .
git commit
# Commit template will open
```

Format:

```text
type(scope): subject

body

footer
```

Types:

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Tests
- `chore`: Maintenance
- `perf`: Performance
- `ci`: CI/CD

Example:

```text
feat(auth): add JWT refresh token functionality

Implement refresh token endpoint to allow users to obtain
new access tokens without re-authenticating.

Closes #123
```

### 5. Push Changes

```bash
git push origin feature/123-feature-name
```

### 6. Create Merge Request

1. Go to GitLab
2. Create MR from your branch to `develop`
3. Fill MR template:
   - Description of changes
   - Related issues
   - Type of change
   - Testing details
4. Assign reviewers
5. Add labels
6. Link to issue

### 7. Code Review

#### For Authors

- Respond to feedback promptly
- Make requested changes
- Push updates to same branch
- Request re-review when ready

#### For Reviewers

- Review within 24 hours
- Be constructive and respectful
- Check:
  - Code quality
  - Tests coverage
  - Documentation
  - Security
  - Performance
- Approve when satisfied

### 8. Merge

After approval:

1. Ensure CI passes
2. Rebase if needed
3. Squash commits if requested
4. Merge to target branch
5. Delete feature branch

## Code Quality Standards

### Python Code

```python
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.schemas.user import UserCreate

async def create_user(
    db: AsyncSession,
    user_data: UserCreate,
) -> User:
    """Create new user.

    Args:
        db: Database session
        user_data: User creation data

    Returns:
        Created user instance

    Raises:
        ValueError: If user already exists
    """
    # Implementation
    pass
```

### Testing

- Test all public functions
- Test edge cases
- Test error conditions
- Use fixtures for setup
- Mock external dependencies

### Documentation

- Docstrings for all public functions
- Type hints everywhere
- Update README for features
- Update API docs
- Add examples

## Pre-commit Configuration

The pre-commit hooks run automatically before each commit.

### Included Checks

1. **Formatting**
   - Black (code formatting)
   - isort (import sorting)
   - Pretty JSON/YAML

2. **Linting**
   - Ruff (Python linting)
   - Markdownlint (Markdown)

3. **Type Checking**
   - MyPy (static type checking)

4. **Security**
   - Bandit (security issues)
   - Safety (dependency vulnerabilities)
   - Private key detection

5. **Testing**
   - Pytest with coverage (min 70%)

6. **General**
   - Trailing whitespace
   - End of file fixer
   - Large files check
   - Merge conflict check

### Manual Run

```bash
# All hooks on all files
pre-commit run --all-files

# Specific hook
pre-commit run black --all-files

# On staged files only
pre-commit run
```

### Update Hooks

```bash
pre-commit autoupdate
```

## Troubleshooting

### Pre-commit Failing

**Black formatting issues:**

```bash
black src/ tests/
git add .
git commit
```

**Import sorting issues:**

```bash
isort src/ tests/
git add .
git commit
```

**Linting errors:**

```bash
ruff check src/ tests/ --fix
```

**Type errors:**

```bash
mypy src/
# Fix type issues in code
```

**Coverage below 70%:**

```bash
# Add more tests
pytest --cov=app --cov-report=term-missing
# Shows which lines need coverage
```

### Test Failures

```bash
# Run specific failing test
pytest tests/path/to/test.py::test_name -v

# Show print statements
pytest -s

# Drop into debugger on failure
pytest --pdb
```

### CI Pipeline Failing

1. Check logs in GitLab
2. Run same commands locally
3. Fix issues
4. Push updates

## Best Practices

### Do's ✅

- Write tests first (TDD)
- Keep commits atomic
- Update documentation
- Run pre-commit before push
- Request review early
- Respond to feedback
- Follow style guide

### Don'ts ❌

- Skip tests
- Commit directly to main/develop
- Ignore CI failures
- Skip code review
- Leave TODO comments
- Commit secrets
- Skip pre-commit hooks

## Getting Help

- Read documentation in `docs/`
- Check existing issues
- Ask in team chat
- Create discussion issue
- Review code examples in `.gitlab/snippets/`

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Pre-commit Documentation](https://pre-commit.com/)
- [Conventional Commits](https://www.conventionalcommits.org/)
