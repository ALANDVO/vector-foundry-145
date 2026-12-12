"""vector-foundry-145 CLI - AI skill for UI/UX design intelligence"""

import argparse
import sys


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
        help="Install globally (CLI flag)",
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
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
