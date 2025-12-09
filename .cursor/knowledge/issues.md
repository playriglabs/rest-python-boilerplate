# Issues & Solutions Knowledge Base

**Last Updated:** 2024-01-15
**Project:** Python Backend API Template

## Known Issues

### 1. Bcrypt Version Warning

**Issue:**

```text
(trapped) error reading bcrypt version
AttributeError: module 'bcrypt' has no attribute '__about__'
```

**Status:** Non-blocking, cosmetic only

**Impact:** LOW - Password hashing still works correctly

**Root Cause:** Version mismatch between passlib and bcrypt

**Solution:**

- Functionality not affected
- Wait for passlib update
- Or pin bcrypt version if needed

**Workaround:** None needed - works correctly despite warning

**Date Discovered:** 2024-01-15

---

### 2. Database Connection on Import

**Issue:** Database engine created on module import, causing connection attempts without database

**Status:** RESOLVED

**Impact:** HIGH - Prevented app import without database

**Root Cause:** Eager initialization of database engine

**Solution:** Implemented lazy initialization pattern

**Implementation:**

```python
engine: AsyncEngine | None = None

def get_engine() -> AsyncEngine:
    global engine
    if engine is None:
        engine = create_async_engine(...)
    return engine
```

**Date Resolved:** 2024-01-15

---

### 3. Missing Dependencies in CI

**Issue:** CI pipeline may fail if dependencies not properly specified

**Status:** MONITORING

**Impact:** MEDIUM - CI failures

**Prevention:**

- Keep requirements.txt updated
- Test CI locally when possible
- Document all dependencies

**Solution:** Ensure all dependencies in requirements.txt

**Date Identified:** 2024-01-15

---

## Common Problems & Solutions

### Problem: Import Errors After Restructuring

**Symptoms:**

- `ModuleNotFoundError: No module named 'src'`
- Import errors after renaming directories

**Solution:**

1. Check all imports use `app.` prefix
2. Update `.gitlab-ci.yml` references
3. Update `pyproject.toml` coverage paths
4. Update pre-commit config
5. Search for old imports: `grep -r "from src" .`

**Prevention:**

- Use absolute imports always
- Search before restructuring
- Update all references

---

### Problem: Database Connection Errors

**Symptoms:**

- `OperationalError: could not connect to server`
- Connection timeout errors

**Solution:**

1. Check DATABASE_URL in .env
2. Verify database is running
3. Check network connectivity
4. Verify credentials
5. Test connection manually

**Prevention:**

- Use connection pooling
- Implement retry logic
- Health checks
- Clear error messages

---

### Problem: Celery Tasks Not Running

**Symptoms:**

- Tasks queued but not executed
- Worker not processing tasks

**Solution:**

1. Check Redis connection
2. Verify worker is running
3. Check task registration
4. Review worker logs
5. Verify broker URL

**Prevention:**

- Health checks
- Monitoring
- Clear error messages
- Documentation

---

### Problem: Pre-commit Hooks Failing

**Symptoms:**

- Pre-commit fails on commit
- Formatting/linting errors

**Solution:**

1. Run `pre-commit run --all-files`
2. Fix reported issues
3. Auto-fix: `black .` and `isort .`
4. Review and commit fixes

**Prevention:**

- Run pre-commit before committing
- Fix issues as you code
- Use IDE formatters

---

### Problem: Coverage Below Threshold

**Symptoms:**

- CI fails with coverage error
- Coverage below 70%

**Solution:**

1. Run coverage locally: `pytest --cov=app`
2. Identify uncovered code
3. Add tests for uncovered areas
4. Review coverage report

**Prevention:**

- Write tests as you code
- Aim for 80%+ coverage
- Review coverage regularly

---

## Troubleshooting Guide

### Application Won't Start

1. **Check imports:**

   ```bash
   python -c "from app.main import app"
   ```

2. **Check dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Check environment:**

   ```bash
   cat .env
   ```

4. **Check logs:**
   - Review error messages
   - Check stack traces

### Tests Failing

1. **Run specific test:**

   ```bash
   pytest tests/unit/test_specific.py -v
   ```

2. **Check fixtures:**

   ```bash
   pytest --fixtures
   ```

3. **Check database:**
   - Verify test database connection
   - Check migrations

### CI Pipeline Failing

1. **Run locally:**

   ```bash
   # Simulate CI
   docker-compose up -d
   pytest --cov=app
   ```

2. **Check logs:**
   - Review GitLab CI logs
   - Check service health

3. **Verify configuration:**
   - Check .gitlab-ci.yml
   - Verify environment variables

---

## Issue Reporting Format

When documenting new issues:

```markdown
### N. Issue Title

**Issue:** Brief description

**Status:** OPEN | RESOLVED | MONITORING

**Impact:** LOW | MEDIUM | HIGH

**Root Cause:** Explanation

**Solution:** Steps to resolve

**Workaround:** Temporary fix if any

**Date Discovered:** YYYY-MM-DD
**Date Resolved:** YYYY-MM-DD (if resolved)
```

---

## Prevention Strategies

1. **Code Reviews** - Catch issues early
2. **Testing** - Prevent regressions
3. **Documentation** - Share knowledge
4. **Monitoring** - Detect issues quickly
5. **Best Practices** - Follow patterns

---

## Lessons Learned

1. **Lazy initialization** prevents import-time connections
2. **Type hints** catch errors early
3. **Testing** builds confidence
4. **Documentation** saves time
5. **Patterns** maintain consistency
