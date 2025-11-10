# Using Beads with Pull Requests

This guide explains how to use beads when contributing to open source projects via pull requests, ensuring your personal planning data doesn't leak into your PRs.

## The Problem

When you use beads on a forked repository to plan your work before submitting a PR, the git hooks automatically stage and commit changes to `.beads/issues.jsonl`. This means:

- ❌ Your personal planning and musings get included in the PR
- ❌ Project maintainers see your internal notes and experiments
- ❌ The PR contains beads history that's not relevant to the upstream project

## The Solution: PR Mode

Beads provides **PR Mode** to disable automatic JSONL staging/import when working on contributions to upstream projects.

### Quick Start

Enable PR mode before working on your PR:

```bash
# Option 1: Environment variable (recommended for temporary PRs)
export BEADS_PR_MODE=1

# Option 2: Configuration (recommended for long-term fork work)
bd config set pr_mode true
```

Now work normally:

```bash
# Your local beads planning works as usual
bd create "Explore authentication flow" -p 2
bd create "Test edge cases" -p 1

# But git hooks won't stage .beads/issues.jsonl
git add src/auth.go
git commit -m "Add OAuth support"
git push origin feature-oauth

# Create PR - no beads data included! ✓
```

### How It Works

When PR mode is enabled, the git hooks detect it and skip JSONL operations:

- **pre-commit**: Skips flushing and staging `.beads/issues.jsonl`
- **post-merge**: Skips importing upstream JSONL changes
- **pre-push**: Skips exporting database to JSONL

You'll see informative messages:

```
ℹ️  bd: PR mode enabled (BEADS_PR_MODE), skipping JSONL auto-staging
   Your local beads changes will not be committed.
```

## Workflows

### Scenario 1: One-Time PR Contribution

You're contributing a single PR to an open source project:

```bash
# Fork and clone the project
git clone https://github.com/you/upstream-project
cd upstream-project

# Initialize beads for local planning (optional)
bd init

# Enable PR mode
export BEADS_PR_MODE=1

# Use beads for your planning
bd create "Research existing auth implementation" -p 2
bd create "Add OAuth provider" -p 1
bd create "Write tests" -p 1

# Work on your changes
git checkout -b add-oauth
# ... make changes ...

# Commit and push (no beads data included)
git add src/
git commit -m "Add OAuth authentication support"
git push origin add-oauth

# Create PR on GitHub
```

### Scenario 2: Long-Term Fork Maintenance

You maintain a fork and regularly contribute PRs:

```bash
# Clone your fork
git clone https://github.com/you/upstream-project
cd upstream-project

# Initialize beads
bd init

# Enable PR mode permanently for this repo
bd config set pr_mode true

# Now all your work respects PR mode
bd create "Feature idea: dark mode" -p 2
git checkout -b feature-dark-mode
# ... work ...
git commit -m "Add dark mode support"
git push origin feature-dark-mode
# PR contains no beads data ✓
```

### Scenario 3: Mixed Workflow (Own Project + PRs)

You work on your own project but occasionally contribute to upstream:

```bash
# Your own project - normal beads usage
cd my-project
bd create "Add feature X" -p 1
git commit -am "Implement feature X"
git push  # .beads/issues.jsonl is committed ✓

# Contributing to upstream - enable PR mode
cd ../upstream-fork
export BEADS_PR_MODE=1
bd create "Fix bug Y" -p 0
git commit -am "Fix bug Y"
git push  # .beads/issues.jsonl is NOT committed ✓
```

## Configuration Options

### Environment Variable (Temporary)

Best for one-time PRs or when you want explicit control:

```bash
# Enable for current shell session
export BEADS_PR_MODE=1

# Enable for single command
BEADS_PR_MODE=1 git commit -m "Add feature"

# Disable
unset BEADS_PR_MODE
```

### Config Setting (Persistent)

Best for long-term fork work:

```bash
# Enable PR mode
bd config set pr_mode true

# Check current setting
bd config get pr_mode

# Disable PR mode
bd config unset pr_mode

# View all config
bd config list
```

### Precedence

Environment variable takes precedence over config:

1. `BEADS_PR_MODE` environment variable (highest priority)
2. `bd config get pr_mode` configuration setting
3. Normal mode (default)

## Best Practices

### ✅ Do

- **Enable PR mode** when working on forks of upstream projects
- **Use beads locally** for planning and organizing your PR work
- **Keep `.beads/` in `.gitignore`** if the upstream project doesn't use beads
- **Document your approach** if you're maintaining a long-term fork

### ❌ Don't

- **Don't commit `.beads/issues.jsonl`** to PRs for projects that don't use beads
- **Don't disable git hooks entirely** - PR mode is safer and more flexible
- **Don't forget to enable PR mode** before starting work on a PR

## Checking PR Mode Status

Verify PR mode is active:

```bash
# Check environment variable
echo $BEADS_PR_MODE

# Check config
bd config get pr_mode

# Test with a commit (hooks will show status)
git commit --allow-empty -m "test"
# Output: ℹ️  bd: PR mode enabled (BEADS_PR_MODE), skipping JSONL auto-staging
```

## Troubleshooting

### Problem: `.beads/issues.jsonl` still being committed

**Solution**: Verify PR mode is enabled:

```bash
# Check environment
echo $BEADS_PR_MODE  # Should output: 1

# Or check config
bd config get pr_mode  # Should output: true

# Verify hooks are installed
ls -la .git/hooks/pre-commit
```

### Problem: Hooks not detecting PR mode

**Solution**: Update your hooks to the latest version:

```bash
# Reinstall hooks
./examples/git-hooks/install.sh

# Or manually update
cp examples/git-hooks/pre-commit .git/hooks/pre-commit
cp examples/git-hooks/post-merge .git/hooks/post-merge
cp examples/git-hooks/pre-push .git/hooks/pre-push
chmod +x .git/hooks/*
```

### Problem: Want to use beads on both fork and upstream

**Solution**: Use separate clones with different settings:

```bash
# Fork for PRs (PR mode enabled)
cd ~/code/upstream-fork
bd config set pr_mode true

# Your own fork/branch (normal mode)
cd ~/code/my-fork
bd config unset pr_mode
```

## Advanced: Selective Beads Commits

If you want to commit *some* beads changes (e.g., issues relevant to the PR):

```bash
# Enable PR mode to prevent auto-staging
export BEADS_PR_MODE=1

# Make your code changes
git add src/feature.go

# Manually stage specific beads changes if needed
git add .beads/issues.jsonl

# Commit
git commit -m "Add feature (with related issue tracking)"
```

## Related Documentation

- [README.md](README.md) - Main beads documentation
- [CONFIG.md](CONFIG.md) - Configuration system details
- [examples/git-hooks/](examples/git-hooks/) - Git hooks implementation
- [FAQ.md](FAQ.md) - Frequently asked questions

## Feedback

If you encounter issues with PR mode or have suggestions for improvement, please:

1. Check existing issues: https://github.com/steveyegge/beads/issues
2. Open a new issue: https://github.com/steveyegge/beads/issues/new
3. Reference issue #207 for context

---

**Summary**: Enable PR mode (`export BEADS_PR_MODE=1` or `bd config set pr_mode true`) when working on PRs to prevent your personal beads planning from being included in pull requests to upstream projects.
