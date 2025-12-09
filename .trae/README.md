# Trae AI Rules & Knowledge Base

This directory contains rules and knowledge base for Trae AI agents working on this project.

## Structure

```text
.trae/
├── README.md              # This file
├── rules/                 # Trae AI rules
│   └── project_rules.md   # Main project rules
└── knowledge/            # Knowledge base
    ├── project_knowledge.md # Main knowledge (quick reference)
    ├── architecture.md   # System architecture
    ├── patterns.md       # Code patterns
    ├── decisions.md      # Architecture decisions
    └── issues.md        # Issues & solutions
```

## Rules

### project_rules.md

The main rules file defines:

- Code quality requirements
- Development processes
- Performance standards
- Security requirements
- Project-specific conventions
- Trae AI operating principles
- **Knowledge and context policy** (MANDATORY)

## Knowledge Base

### project_knowledge.md

Main knowledge base with quick reference:

- Overview and technology stack
- Architecture map
- API endpoints
- Security
- Data models
- Configuration
- Testing
- Development flow

### architecture.md

Detailed system architecture:

- Directory structure
- Layer responsibilities
- Core components
- Data flow
- Key files reference

### patterns.md

Code patterns and conventions:

- API route pattern
- Service layer pattern
- Repository pattern
- Model pattern
- Schema pattern
- Background task pattern
- Webhook handler pattern
- And more...

### decisions.md

Architecture decisions:

- Why decisions were made
- Alternatives considered
- Impact analysis
- Decision log format

### issues.md

Known issues and solutions:

- Known problems
- Common issues
- Troubleshooting guides
- Prevention strategies

## Usage

### For Trae AI Agents

**Before ANY action:**

1. Read `project_rules.md` - Understand rules and requirements
2. Read `project_knowledge.md` - Get quick overview
3. Read relevant knowledge files - Get detailed context
4. Explore codebase - Use codebase_search, grep, read_file
5. Then proceed with work

**During work:**

- Follow rules
- Reference knowledge base
- Maintain consistency
- Update knowledge base

**After work:**

- Update knowledge base
- Document new patterns
- Record decisions
- Note issues/solutions

### For Developers

**Understanding rules:**

- Read `rules/project_rules.md` for guidelines
- Understand enforcement
- Follow patterns

**Using knowledge base:**

- Reference for patterns
- Check for decisions
- Review issues
- Understand context

## Enforcement

### Trae AI Requirements

**MUST:**

- ✅ Explore before acting
- ✅ Read knowledge base
- ✅ Update knowledge base
- ✅ Follow patterns
- ✅ Maintain consistency

**MUST NOT:**

- ❌ Skip exploration
- ❌ Ignore knowledge base
- ❌ Break patterns
- ❌ Hardcode logic
- ❌ Skip documentation

### Violation Handling

If rules are violated:

1. Stop current work
2. Perform proper exploration
3. Read knowledge base
4. Then proceed correctly

## Maintenance

### Updating Rules

**When to update:**

- New requirements emerge
- Patterns change
- Best practices evolve
- Team decisions

**How to update:**

1. Edit rule file
2. Update knowledge base if needed
3. Test with AI agent
4. Document changes

### Updating Knowledge Base

**When to update:**

- Architecture changes
- New patterns created
- Decisions made
- Issues solved
- Context changes

**How to update:**

1. Identify relevant file
2. Add information
3. Follow structure
4. Include examples
5. Add dates

## Template Considerations

Since this is a template project:

- Rules should be adaptable
- Knowledge should guide customization
- Patterns should be generic
- Documentation should help users

## Relationship with .cursor

This `.trae` directory works alongside `.cursor`:

- `.cursor` - Cursor IDE specific rules
- `.trae` - Trae AI specific rules
- Both share similar knowledge base structure
- Both enforce exploration and knowledge updates

---

**Remember:** Rules guide, knowledge informs, patterns maintain consistency!
