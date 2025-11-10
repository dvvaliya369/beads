#!/bin/bash
#
# Install bd git hooks
#
# This script installs bd git hooks either to .beads/hooks/ (shareable via git)
# or .git/hooks/ (legacy, local only).
#
# Usage:
#   ./examples/git-hooks/install.sh           # Install to .beads/hooks/ (default, shareable)
#   ./examples/git-hooks/install.sh --legacy  # Install to .git/hooks/ (local only)

set -e

# Parse arguments
INSTALL_MODE="shared"  # default to shared mode
if [ "$1" = "--legacy" ]; then
    INSTALL_MODE="legacy"
fi

# Check if we're in a git repository
if [ ! -d .git ]; then
    echo "Error: Not in a git repository root" >&2
    echo "Run this script from the root of your git repository" >&2
    exit 1
fi

# Check if we're in a bd workspace
if [ ! -d .beads ]; then
    echo "Error: Not in a bd workspace" >&2
    echo "Run 'bd init' first" >&2
    exit 1
fi

# Find the script directory (handles being called from anywhere)
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Hooks to install
HOOKS="pre-commit post-merge pre-push"

if [ "$INSTALL_MODE" = "shared" ]; then
    # Install to .beads/hooks/ (shareable via git)
    HOOKS_DIR=".beads/hooks"
    echo "Installing bd git hooks to $HOOKS_DIR (shareable via git)..."
    
    # Create hooks directory if it doesn't exist
    mkdir -p "$HOOKS_DIR"
    
    for hook in $HOOKS; do
        src="$SCRIPT_DIR/$hook"
        dst="$HOOKS_DIR/$hook"
        
        if [ ! -f "$src" ]; then
            echo "Warning: Hook $hook not found at $src" >&2
            continue
        fi
        
        # Copy and make executable
        cp "$src" "$dst"
        chmod +x "$dst"
        echo "  Installed $hook"
    done
    
    # Configure git to use .beads/hooks/
    echo "  Configuring git to use $HOOKS_DIR..."
    git config core.hooksPath "$HOOKS_DIR"
    
    echo ""
    echo "✓ Git hooks installed successfully (shareable mode)"
    echo ""
    echo "Hooks installed in: $HOOKS_DIR"
    echo "  pre-commit  - Flushes pending bd changes to JSONL before commit"
    echo "  post-merge  - Imports updated JSONL after git pull/merge"
    echo "  pre-push    - Exports database to JSONL before push (prevents stale JSONL)"
    echo ""
    echo "✓ Configured git to use shareable hooks (core.hooksPath = $HOOKS_DIR)"
    echo ""
    echo "Benefits:"
    echo "  • Hooks are tracked in git and shared with team members"
    echo "  • New clones automatically get hooks after 'git clone'"
    echo "  • No need to run 'bd init' just to get hooks"
    echo ""
    echo "To uninstall:"
    echo "  git config --unset core.hooksPath"
    echo "  rm -rf $HOOKS_DIR"
    
else
    # Install to .git/hooks/ (legacy mode)
    HOOKS_DIR=".git/hooks"
    echo "Installing bd git hooks to $HOOKS_DIR (legacy mode, local only)..."
    
    for hook in $HOOKS; do
        src="$SCRIPT_DIR/$hook"
        dst="$HOOKS_DIR/$hook"
        
        if [ ! -f "$src" ]; then
            echo "Warning: Hook $hook not found at $src" >&2
            continue
        fi
        
        # Backup existing hook if present
        if [ -f "$dst" ]; then
            backup="$dst.backup-$(date +%Y%m%d-%H%M%S)"
            echo "  Backing up existing $hook to $backup"
            mv "$dst" "$backup"
        fi
        
        # Copy and make executable
        cp "$src" "$dst"
        chmod +x "$dst"
        echo "  Installed $hook"
    done
    
    echo ""
    echo "✓ Git hooks installed successfully (legacy mode)"
    echo ""
    echo "Hooks installed in: $HOOKS_DIR"
    echo "  pre-commit  - Flushes pending bd changes to JSONL before commit"
    echo "  post-merge  - Imports updated JSONL after git pull/merge"
    echo "  pre-push    - Exports database to JSONL before push (prevents stale JSONL)"
    echo ""
    echo "Note: These hooks are local only (not shared via git)"
    echo "To use shareable hooks, run: ./examples/git-hooks/install.sh"
    echo ""
    echo "To uninstall, remove the hooks from $HOOKS_DIR"
fi
