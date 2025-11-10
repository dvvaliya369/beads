#!/usr/bin/env python3
"""Test script to verify path normalization for Windows and Unix paths."""

import os
import sys

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from beads_mcp.server import _resolve_workspace_root as server_resolve
from beads_mcp.tools import _resolve_workspace_root as tools_resolve


def test_path_normalization():
    """Test path normalization with various path formats."""
    
    # Test cases with different path formats
    test_cases = [
        # Unix-style paths
        "/home/user/project",
        "/home/user/project/",
        "/home/user/../user/project",
        
        # Windows-style paths (will be normalized on any OS)
        r"C:\Users\chris\Documents\DEV_R\quarto-cli",
        r"C:\Users\chris\Documents\DEV_R\quarto-cli\\",
        r"C:/Users/chris/Documents/DEV_R/quarto-cli",
        
        # Mixed paths
        r"C:\Users\chris/Documents\DEV_R/quarto-cli",
        
        # Current directory
        ".",
        "./",
    ]
    
    print("Testing path normalization...")
    print("=" * 80)
    
    for test_path in test_cases:
        print(f"\nInput path: {test_path!r}")
        
        # Test normalization
        try:
            normalized = os.path.abspath(os.path.normpath(test_path))
            print(f"  Normalized: {normalized}")
            print(f"  Exists: {os.path.exists(normalized)}")
            print(f"  Is dir: {os.path.isdir(normalized) if os.path.exists(normalized) else 'N/A'}")
        except Exception as e:
            print(f"  Error normalizing: {e}")
        
        # Test server resolve (only for existing paths)
        if os.path.exists(test_path):
            try:
                resolved = server_resolve(test_path)
                print(f"  Server resolved: {resolved}")
            except Exception as e:
                print(f"  Server resolve error: {e}")
            
            # Test tools resolve
            try:
                resolved = tools_resolve(test_path)
                print(f"  Tools resolved: {resolved}")
            except Exception as e:
                print(f"  Tools resolve error: {e}")
    
    print("\n" + "=" * 80)
    print("Path normalization test complete!")


def test_git_output_normalization():
    """Test that git output is properly normalized."""
    
    print("\n\nTesting git output normalization...")
    print("=" * 80)
    
    # Simulate git output on Windows (forward slashes)
    git_outputs = [
        "C:/Users/chris/Documents/DEV_R/quarto-cli",
        "/home/user/project",
        "C:/Program Files/Git/repo",
    ]
    
    for git_output in git_outputs:
        print(f"\nGit output: {git_output!r}")
        normalized = os.path.normpath(git_output)
        print(f"  Normalized: {normalized}")
        print(f"  OS separator: {os.sep}")
        print(f"  Contains backslash: {chr(92) in normalized}")
        print(f"  Contains forward slash: {'/' in normalized}")
    
    print("\n" + "=" * 80)
    print("Git output normalization test complete!")


if __name__ == "__main__":
    test_path_normalization()
    test_git_output_normalization()
