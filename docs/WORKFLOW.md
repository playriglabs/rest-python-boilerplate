# Development Workflow

## Branch Strategy

### Main Branches

- `main` - Production-ready code
- `develop` - Integration branch for features

### Supporting Branches

- `feature/*` - New features
- `bugfix/*` - Bug fixes
- `hotfix/*` - Urgent production fixes
- `release/*` - Release preparation

## Git Flow

### Starting New Work

1. **Create Issue**

   ```bash
   # Create issue in GitLab first, note the issue number
   ```

2. **Create Branch**

   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/123-feature-name
   ```

3. **Configure Commit Template**

   ```bash
   git config commit.template .gitmessage
   ```

### Development Cycle

1. **Make Changes**

   ```bash
   # Make your changes
   git add .
   git commit
   # Follow the commit template
   ```

2. **Keep Updated**

   ```bash
   git fetch origin
   git rebase origin/develop
   ```

3. **Push Changes**

   ```bash
   git push origin feature/123-feature-name
   ```

### Code Review

1. **Create Merge Request**
   - Use MR template
   - Reference related issues
   - Assign reviewers
   - Add labels

2. **Address Feedback**

   ```bash
   # Make requested changes
   git add .
   git commit
   git push origin feature/123-feature-name
   ```

3. **Squash Commits (if needed)**

   ```bash
   git rebase -i origin/develop
   # Squash/fixup commits
   git push --force-with-lease origin feature/123-feature-name
   ```

## Commit Guidelines

### Format

```text
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Tests
- `chore`: Maintenance
- `perf`: Performance
- `ci`: CI/CD
- `build`: Build system
- `revert`: Revert commit

### Examples

```bash
feat(auth): add JWT authentication

Implement JWT-based authentication system with refresh tokens.
Includes middleware for protected routes.

Closes #123
```

```bash
fix(api): resolve user creation validation error

Fixed validation logic that was rejecting valid email addresses
containing special characters.

Fixes #456
```

## Code Review Checklist

### For Authors

- [ ] Code follows style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] Self-reviewed
- [ ] No commented code
- [ ] No console logs
- [ ] Breaking changes documented

### For Reviewers

- [ ] Code is readable and maintainable
- [ ] Logic is correct
- [ ] Edge cases handled
- [ ] Tests are adequate
- [ ] Security implications considered
- [ ] Performance implications considered
- [ ] Documentation is clear

## Release Process

1. **Create Release Branch**

   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b release/v1.0.0
   ```

2. **Prepare Release**
   - Update version numbers
   - Update CHANGELOG.md
   - Final testing

3. **Merge to Main**

   ```bash
   git checkout main
   git merge --no-ff release/v1.0.0
   git tag -a v1.0.0 -m "Version 1.0.0"
   git push origin main --tags
   ```

4. **Merge Back to Develop**

   ```bash
   git checkout develop
   git merge --no-ff release/v1.0.0
   git push origin develop
   ```

## Hotfix Process

1. **Create Hotfix Branch**

   ```bash
   git checkout main
   git pull origin main
   git checkout -b hotfix/critical-bug
   ```

2. **Fix and Test**

   ```bash
   # Make fix
   git add .
   git commit -m "fix: resolve critical bug"
   ```

3. **Merge to Main and Develop**

   ```bash
   git checkout main
   git merge --no-ff hotfix/critical-bug
   git tag -a v1.0.1 -m "Hotfix 1.0.1"
   git push origin main --tags

   git checkout develop
   git merge --no-ff hotfix/critical-bug
   git push origin develop
   ```

## Best Practices

### Do's

- ✅ Write descriptive commit messages
- ✅ Keep commits atomic and focused
- ✅ Write tests for new code
- ✅ Update documentation
- ✅ Rebase before merging
- ✅ Use meaningful branch names
- ✅ Review your own code first

### Don'ts

- ❌ Commit directly to main/develop
- ❌ Push broken code
- ❌ Commit secrets or credentials
- ❌ Leave debug code
- ❌ Ignore CI failures
- ❌ Skip code review
- ❌ Force push to shared branches

## CI/CD Pipeline

### Stages

1. **Lint** - Code quality checks
2. **Test** - Run test suites
3. **Build** - Build artifacts
4. **Deploy** - Deploy to environments

### Pipeline Triggers

- Push to any branch: Lint + Test
- Push to develop: Lint + Test + Build + Deploy to Staging
- Push to main: Lint + Test + Build + Manual Deploy to Production

## Environment Variables

### Required Variables

```bash
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db
REDIS_URL=redis://host:6379/0
SECRET_KEY=your-secret-key
API_KEY=your-api-key
```

### CI/CD Variables (GitLab)

- `CI_REGISTRY_USER`
- `CI_REGISTRY_PASSWORD`
- `STAGING_WEBHOOK_URL`
- `PRODUCTION_WEBHOOK_URL`

## Useful Commands

```bash
# Setup commit template
git config commit.template .gitmessage

# View branch history
git log --oneline --graph --all

# Clean up local branches
git branch --merged | grep -v "\*" | xargs -n 1 git branch -d

# Update from upstream
git fetch origin && git rebase origin/develop

# Stash changes
git stash push -m "WIP: feature description"

# Apply stash
git stash pop

# Amend last commit
git commit --amend

# Interactive rebase
git rebase -i HEAD~3
```
