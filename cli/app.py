"""vector-foundry-145 CLI - AI skill for UI/UX design intelligence"""

import argparse
import sys
import json


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="uipro",
        description="An AI skill that provides design intelligence for building professional UI/UX across multiple platforms.",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # --- init command ---
    init_parser = subparsers.add_parser("init", help="Initialize a new project")
    init_parser.add_argument(
        "--ai",
        required=True,
        choices=[
            "claude",
            "cursor",
            "windsurf",
            "antigravity",
            "copilot",
            "roocode",
            "kiro",
            "codex",
            "qoder",
            "gemini",
            "trae",
            "opencode",
            "continue",
            "codebuddy",
            "droid",
            "kilocode",
            "warp",
            "augment",
            "codewhale",
            "universal",
            "all",
        ],
        help="AI platform type",
    )
    init_parser.add_argument(
        "--global",
        action="store_true",
        default=False,
        dest="is_global",
        help="Install the CLI globally (system-wide, available in PATH)",
    )

    # --- version command ---
    version_parser = subparsers.add_parser("version", help="Show version information")
    version_parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format",
    )

    args = parser.parse_args()

    if args.command == "init":
        if args.ai:
            print(f"Initializing project for AI platform: {args.ai}")
            if args.is_global:
                print("--global flag recognized: installing globally")
            # Core init logic would go here
            print("Project initialization complete.")
        else:
            parser.print_help()
            sys.exit(1)
    elif args.command == "version":
        version_info = {
            "version": "1.1.0",
            "author": "Alan Vo",
            "website": "https://alanvo.net",
            "x": "https://x.com/alanvoasi",
        }
        if args.format == "json":
            print(json.dumps(version_info))
        else:
            print(f"vector-foundry-145 CLI v{version_info['version']}")
            print(f"Author: {version_info['author']}")
            print(f"Website: {version_info['website']}")
            print(f"X: {version_info['x']}")
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
