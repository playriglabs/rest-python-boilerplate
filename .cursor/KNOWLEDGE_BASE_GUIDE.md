# Knowledge Base Guide for AI Agents

## Quick Start

**Before ANY action, you MUST:**

1. **Read this guide** - Understand knowledge base structure
2. **Read main rules** - `.cursor/rules/00-main.mdc`
3. **Explore codebase** - Use codebase_search, grep, read_file
4. **Read knowledge base** - Check `.cursor/knowledge/` files
5. **Then proceed** - With full context

---

## Knowledge Base Files

### 1. architecture.md

**Purpose:** System design and structure

**Read when:**

- Understanding system architecture
- Making architectural decisions
- Adding new components
- Refactoring structure

**Contains:**

- Directory structure
- Layer responsibilities
- Core components
- Data flow
- Technology choices

### 2. patterns.md

**Purpose:** Code patterns and conventions

**Read when:**

- Writing new code
- Looking for examples
- Understanding conventions
- Learning best practices

**Contains:**

- Common patterns
- Implementation examples
- Best practices
- Pattern evolution

### 3. decisions.md

**Purpose:** Architecture decisions and rationale

**Read when:**

- Understanding why something was done
- Making similar decisions
- Evaluating alternatives
- Reviewing project history

**Contains:**

- Key decisions
- Rationale
- Alternatives considered
- Impact analysis

### 4. issues.md

**Purpose:** Problems and solutions

**Read when:**

- Encountering problems
- Looking for solutions
- Understanding known issues
- Troubleshooting

**Contains:**

- Known issues
- Solutions
- Workarounds
- Troubleshooting guides

### 5. project-context.md

**Purpose:** Project overview and context

**Read when:**

- Starting work on project
- Understanding project purpose
- Customizing template
- Learning workflow

**Contains:**

- Project overview
- Technology stack
- Development workflow
- Customization guide

---

## Reading Strategy

### For New Work

1. **Start with context:**
   - Read `project-context.md`
   - Understand project purpose
   - Learn technology stack

2. **Understand architecture:**
   - Read `architecture.md`
   - Understand structure
   - Learn components

3. **Check patterns:**
   - Read `patterns.md`
   - Find relevant patterns
   - Understand conventions

4. **Review decisions:**
   - Read `decisions.md`
   - Understand rationale
   - Learn from history

5. **Check issues:**
   - Read `issues.md`
   - Avoid known problems
   - Learn solutions

### For Specific Tasks

**Adding new feature:**

- `architecture.md` - Structure
- `patterns.md` - Patterns
- `decisions.md` - Similar decisions

**Fixing bug:**

- `issues.md` - Known issues
- `patterns.md` - Related patterns
- `decisions.md` - Relevant decisions

**Refactoring:**

- `architecture.md` - Current structure
- `patterns.md` - Patterns to follow
- `decisions.md` - Why current design

---

## Update Strategy

### When to Update

**Update knowledge base when:**

- Making architectural decisions
- Creating new patterns
- Solving complex problems
- Discovering issues
- Making important changes
- Learning new information

### How to Update

1. **Identify file:**
   - Architecture → `architecture.md`
   - Patterns → `patterns.md`
   - Decisions → `decisions.md`
   - Issues → `issues.md`
   - Context → `project-context.md`

2. **Add information:**
   - Use clear structure
   - Include examples
   - Add dates
   - Reference files

3. **Maintain format:**
   - Follow existing structure
   - Use consistent style
   - Add to appropriate section

### Update Format

```markdown
## New Section/Item

**Date:** YYYY-MM-DD

### Description
Clear description.

### Example
[Code example]

### Rationale
Why this was done.

### Related Files
- `path/to/file.py`
```

---

## Template Considerations

**Remember this is a template:**

- Knowledge should guide customization
- Patterns should be adaptable
- Examples should be clear
- Documentation should help users

**When updating:**

- Think about template users
- Document customization points
- Provide clear examples
- Maintain flexibility

---

## Enforcement

### Mandatory Reading

**Before ANY action:**

- ✅ Read relevant knowledge files
- ✅ Understand context
- ✅ Check for patterns
- ✅ Review decisions

### Mandatory Updates

**After significant work:**

- ✅ Update knowledge base
- ✅ Document patterns
- ✅ Record decisions
- ✅ Note issues/solutions

---

## Best Practices

1. **Read early** - Before starting work
2. **Read often** - During work
3. **Update immediately** - After discoveries
4. **Keep current** - Regular maintenance
5. **Be specific** - Include examples
6. **Be clear** - Simple language
7. **Be organized** - Follow structure

---

## Summary

**Golden Rules:**

1. ✅ Always read knowledge base before work
2. ✅ Always update knowledge base after work
3. ✅ Always maintain consistency
4. ✅ Always think template adaptability
5. ✅ Always document clearly

**Knowledge base is your memory - use it!**
