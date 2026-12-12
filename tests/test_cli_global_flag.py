"""Test that --global CLI flag is recognized."""
import subprocess
import sys
import os

# Add the repo to path
sys.path.insert(0, os.path.dirname(__file__))

from cli.app import main


def test_cli_global_flag_recognized():
    """Test that --global flag is accepted without 'unknown option' error."""
    # Test 1: --global with --ai claude should work
    result = subprocess.run(
        [sys.executable, "-m", "cli.app", "init", "--ai", "claude", "--global"],
        capture_output=True,
        text=True,
        cwd="/var/lib/alan-portfolio/workspaces/alan/vector-foundry-145",
    )
    assert result.returncode == 0, f"Expected returncode 0, got {result.returncode}. stderr: {result.stderr}"
    assert "unknown option" not in result.stderr, f"Got 'unknown option' error: {result.stderr}"
    assert "--global" in result.stdout or "globally" in result.stdout.lower(), (
        f"Expected --global handling in output, got stdout: {result.stdout}, stderr: {result.stderr}"
    )

    # Test 2: --global with --ai all should work
    result2 = subprocess.run(
        [sys.executable, "-m", "cli.app", "init", "--ai", "all", "--global"],
        capture_output=True,
        text=True,
        cwd="/var/lib/alan-portfolio/workspaces/alan/vector-foundry-145",
    )
    assert result2.returncode == 0, f"Expected returncode 0, got {result2.returncode}. stderr: {result2.stderr}"
    assert "unknown option" not in result2.stderr, f"Got 'unknown option' error: {result2.stderr}"

    # Test 3: Without --global should still work
    result3 = subprocess.run(
        [sys.executable, "-m", "cli.app", "init", "--ai", "cursor"],
        capture_output=True,
        text=True,
        cwd="/var/lib/alan-portfolio/workspaces/alan/vector-foundry-145",
    )
    assert result3.returncode == 0, f"Expected returncode 0, got {result3.returncode}. stderr: {result3.stderr}"
    assert "unknown option" not in result3.stderr, f"Got 'unknown option' error: {result3.stderr}"

    print("All tests passed!")


if __name__ == "__main__":
    test_cli_global_flag_recognized()
