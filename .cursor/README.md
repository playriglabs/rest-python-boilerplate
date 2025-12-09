# Cursor Rules & Knowledge Base

This directory contains rules and knowledge base for AI agents working on this project.

## Structure

```text
.cursor/
├── README.md              # This file
├── rules/                 # AI agent rules
│   ├── 00-main.mdc       # Main rules (exploration, knowledge)
│   ├── 01-exploration.mdc # Exploration & knowledge rules
│   ├── 02-template-adaptability.mdc # Template rules
│   └── gitlab.mdc        # GitLab workflow rules
└── knowledge/            # Knowledge base
    ├── README.md         # Knowledge base guide
    ├── architecture.md   # System architecture
    ├── patterns.md       # Code patterns
    ├── decisions.md      # Architecture decisions
    ├── issues.md        # Issues & solutions
    └── project-context.md # Project context
```

## Rules

### Priority Order

Rules are applied in priority order (lower number = higher priority):

1. **00-main.mdc** - Core principles, exploration, knowledge management
2. **01-exploration.mdc** - Mandatory exploration and knowledge base rules
3. **02-template-adaptability.mdc** - Template-specific adaptability rules
4. **gitlab.mdc** - GitLab workflow and CI/CD rules

### Rule Files

**00-main.mdc:**

- Core AI agent principles
- Exploration requirements
- Knowledge base management
- Workflow enforcement
- Template adaptability

**01-exploration.mdc:**

- Mandatory exploration before actions
- Knowledge base reading requirements
- Knowledge base update requirements
- Exploration tools and techniques

**02-template-adaptability.mdc:**

- Template/boilerplate considerations
- Generic code requirements
- Configuration over code
- Documentation requirements
- Self-growth mechanisms

**gitlab.mdc:**

- GitLab workflow standards
- CI/CD pipeline rules
- Branch strategy
- Commit conventions

## Knowledge Base

The knowledge base (`.cursor/knowledge/`) is a living documentation that:

- Stores project knowledge
- Documents patterns and decisions
- Records issues and solutions
- Provides context for AI agents
- Guides development

See `.cursor/knowledge/README.md` for details.

## Usage

### For AI Agents

**Before any action:**

1. Read `00-main.mdc` for core principles
2. Read `01-exploration.mdc` for exploration requirements
3. Explore codebase
4. Read relevant knowledge base files
5. Then proceed with work

**During work:**

- Follow rules
- Reference knowledge base
- Maintain consistency
- Update knowledge base

### For Developers

**Understanding rules:**

- Read rule files for guidelines
- Understand enforcement
- Follow patterns

**Using knowledge base:**

- Reference for patterns
- Check for decisions
- Review issues
- Understand context

## Enforcement

### AI Agent Requirements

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

---

**Remember:** Rules guide, knowledge informs, patterns maintain consistency!
