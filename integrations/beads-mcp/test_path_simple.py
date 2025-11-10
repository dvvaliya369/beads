#!/usr/bin/env python3
"""Simple test script to verify path normalization logic."""

import os


def test_path_normalization():
    """Test path normalization with various path formats."""
    
    # Test cases with different path formats
    test_cases = [
        # Unix-style paths
        ("/home/user/project", "/home/user/project"),
        ("/home/user/project/", "/home/user/project"),
        
        # Windows-style paths (will be normalized on any OS)
        (r"C:\Users\chris\Documents\DEV_R\quarto-cli", None),  # Will vary by OS
        (r"C:/Users/chris/Documents/DEV_R/quarto-cli", None),
        
        # Current directory
        (".", os.getcwd()),
    ]
    
    print("Testing path normalization...")
    print("=" * 80)
    print(f"Current OS: {os.name}")
    print(f"Path separator: {os.sep!r}")
    print()
    
    for test_path, expected in test_cases:
        print(f"Input path: {test_path!r}")
        
        # Test normalization
        try:
            normalized = os.path.abspath(os.path.normpath(test_path))
            print(f"  Normalized: {normalized}")
            
            if expected and normalized != expected:
                print(f"  ⚠️  Expected: {expected}")
            else:
                print(f"  ✓ Normalized successfully")
                
        except Exception as e:
            print(f"  ✗ Error normalizing: {e}")
        
        print()
    
    print("=" * 80)


def test_git_output_normalization():
    """Test that git output is properly normalized."""
    
    print("\nTesting git output normalization...")
    print("=" * 80)
    
    # Simulate git output on Windows (forward slashes)
    git_outputs = [
        "C:/Users/chris/Documents/DEV_R/quarto-cli",
        "/home/user/project",
        "C:/Program Files/Git/repo",
    ]
    
    for git_output in git_outputs:
        print(f"Git output: {git_output!r}")
        normalized = os.path.normpath(git_output)
        print(f"  Normalized: {normalized}")
        
        # Check if normalization changed the path
        if git_output != normalized:
            print(f"  ✓ Path was normalized (separators converted)")
        else:
            print(f"  ℹ Path unchanged (already in correct format)")
        
        print()
    
    print("=" * 80)


def test_windows_path_scenarios():
    """Test specific Windows path scenarios."""
    
    print("\nTesting Windows path scenarios...")
    print("=" * 80)
    
    # Test the exact scenario from the issue
    windows_path = r"C:\Users\chris\Documents\DEV_R\quarto-cli"
    git_output = "C:/Users/chris/Documents/DEV_R/quarto-cli"
    
    print(f"Windows input: {windows_path!r}")
    normalized_input = os.path.normpath(windows_path)
    print(f"  Normalized input: {normalized_input}")
    
    print(f"\nGit output: {git_output!r}")
    normalized_output = os.path.normpath(git_output)
    print(f"  Normalized output: {normalized_output}")
    
    print(f"\nAre they equivalent after normalization?")
    print(f"  {normalized_input == normalized_output}")
    
    # On Unix systems, they won't be equal because C: is treated as a directory
    # On Windows systems, they should be equal after normalization
    if os.name == 'nt':
        if normalized_input == normalized_output:
            print("  ✓ Paths match on Windows")
        else:
            print("  ✗ Paths don't match on Windows (unexpected)")
    else:
        print("  ℹ Running on Unix - Windows path comparison not applicable")
    
    print("\n" + "=" * 80)


if __name__ == "__main__":
    test_path_normalization()
    test_git_output_normalization()
    test_windows_path_scenarios()
    print("\n✓ All tests completed!")
