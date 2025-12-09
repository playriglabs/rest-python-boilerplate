# Project Context Knowledge Base

**Last Updated:** 2024-01-15
**Project:** Python Backend API Template

## Project Overview

### Purpose

This is a **boilerplate/template project** for creating FastAPI-based REST APIs. It provides:

- Complete project structure
- Best practices implementation
- Common patterns and conventions
- CI/CD pipeline
- Documentation
- Testing setup

### Target Users

- Developers starting new FastAPI projects
- Teams needing a standardized structure
- Projects requiring async operations
- Applications needing background tasks

### Key Characteristics

- **Template/Boilerplate** - Designed to be cloned and customized
- **Generic** - Not tied to specific business logic
- **Adaptable** - Flexible for various use cases
- **Maintainable** - Clear structure and patterns
- **Production-ready** - Includes CI/CD, testing, security

---

## Technology Stack

### Core

- **Python:** 3.10, 3.11, 3.12
- **FastAPI:** 0.109.0
- **SQLAlchemy:** 2.0.25 (async)
- **Pydantic:** 2.5.3
- **Uvicorn:** 0.27.0

### Database

- **PostgreSQL:** 15+ (primary)
- **Redis:** 7+ (cache, Celery broker)

### Background Tasks

- **Celery:** 5.3.6
- **Redis:** Broker and backend

### Development

- **Pytest:** Testing
- **Black:** Code formatting
- **Ruff:** Linting
- **MyPy:** Type checking
- **Pre-commit:** Git hooks

### Infrastructure

- **Docker:** Containerization
- **GitLab CI/CD:** Pipeline
- **Alembic:** Migrations

---

## Project Structure Philosophy

### Why This Structure?

1. **Layered Architecture**
   - Clear separation of concerns
   - Easy to test
   - Maintainable

2. **Async Throughout**
   - Better performance
   - Modern Python
   - Required for FastAPI

3. **Type Hints**
   - Better IDE support
   - Catch errors early
   - Self-documenting

4. **Configuration Management**
   - Environment-based
   - Type-safe
   - Validated

---

## Development Workflow

### Getting Started

1. Clone template
2. Install dependencies
3. Configure environment
4. Run migrations
5. Start development

### Daily Workflow

1. Create feature branch
2. Make changes
3. Run tests
4. Format code
5. Commit (pre-commit runs)
6. Push and create MR

### Code Quality

- Pre-commit hooks enforce quality
- CI pipeline validates
- Coverage minimum: 70%
- All tests must pass

---

## Customization Guide

### For New Projects

1. **Update Configuration**
   - Change APP_NAME
   - Update environment variables
   - Configure database

2. **Add Business Logic**
   - Create models
   - Add services
   - Implement routes

3. **Customize Structure**
   - Add domain-specific modules
   - Organize by feature if needed
   - Maintain patterns

4. **Update Documentation**
   - Update README
   - Document APIs
   - Add project-specific docs

---

## Template-Specific Considerations

### What to Keep

- Project structure
- Patterns and conventions
- CI/CD pipeline
- Testing setup
- Code quality tools

### What to Customize

- Business logic
- Models and schemas
- API endpoints
- Services
- Configuration values

### What to Add

- Domain-specific code
- Business rules
- External integrations
- Custom middleware
- Additional utilities

---

## Best Practices

### Code Organization

- Follow existing patterns
- Maintain layer separation
- Use type hints
- Write tests

### Documentation

- Update knowledge base
- Document decisions
- Add examples
- Keep README current

### Testing

- Write tests for new code
- Maintain coverage
- Test edge cases
- Integration tests for APIs

### Security

- Never commit secrets
- Use environment variables
- Validate inputs
- Hash passwords

---

## Common Customizations

### Adding New Features

1. **New Model:**
   - Create in `app/models/`
   - Add to `__init__.py`
   - Create migration

2. **New API Endpoint:**
   - Add route in `app/api/v1/routes/`
   - Create service if needed
   - Add schemas
   - Write tests

3. **New Background Task:**
   - Add to `app/tasks/`
   - Register in `celery_app.py`
   - Add to beat schedule if periodic

4. **New Configuration:**
   - Add to `app/config/settings.py`
   - Update `.env.example`
   - Document usage

---

## Maintenance

### Regular Tasks

- Update dependencies
- Review security
- Update documentation
- Refactor as needed
- Review patterns

### Knowledge Base Updates

- Document new patterns
- Record decisions
- Update issues
- Keep context current

### Template Evolution

- Add new features
- Improve patterns
- Update best practices
- Maintain compatibility

---

## Resources

### Documentation

- `README.md` - Project overview
- `docs/` - Detailed documentation
- `.cursor/knowledge/` - Knowledge base

### Configuration

- `.env.example` - Environment template
- `pyproject.toml` - Tool configuration
- `.gitlab-ci.yml` - CI/CD pipeline

### Code Examples

- `.gitlab/snippets/` - Code snippets
- `app/` - Implementation examples
- `tests/` - Test examples

---

## Project Evolution

### Version History

- **0.1.0** (2024-01-15): Initial template
  - Basic structure
  - FastAPI setup
  - Database integration
  - Testing setup
  - CI/CD pipeline

### Future Considerations

- GraphQL support
- WebSocket support
- Rate limiting
- API versioning
- Monitoring/observability

---

## Notes for AI Agents

### When Working on This Project

1. **Always explore first** - Understand before changing
2. **Read knowledge base** - Check for patterns and decisions
3. **Update knowledge** - Document new patterns and decisions
4. **Maintain consistency** - Follow existing patterns
5. **Think template** - Make changes adaptable

### Template Adaptability

- Don't hardcode business logic
- Make features configurable
- Document customization points
- Provide clear examples
- Maintain flexibility

### Knowledge Base Maintenance

- Update when patterns change
- Document new decisions
- Record issues and solutions
- Keep context current
- Share learnings

---

## Contact & Support

For template-related questions:

- Check documentation
- Review knowledge base
- Check issues and solutions
- Review patterns and decisions
