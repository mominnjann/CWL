import argparse

from main import(
    create_app,
    list_apps,
    delete_app,
    interactive_mode
)

VERSION = "1.0.0"

def main():
    parser = argparse.ArgumentParser(
        prog="cwl",
        usage=argparse.SUPPRESS,
        description="""
CWL - Command Line Web Launcher

Create and manage website application launchers
directly from your Linux terminal.

CWL allows you to create, list and delete
website shortcuts on your Linux desktop.
""",
        epilog="""
Examples:
  cwl
  cwl create GitHub https://github.com
  cwl list
  cwl delete GitHub
  cwl --version

Use 'cwl <command> --help' for command-specific help.
""",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"CWL {VERSION}",
        help="Display CWL version information"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        title="Available Commands",
        metavar="COMMAND"
    )

    # Create Command Definition

    create_parser = subparsers.add_parser(
        "create",
        help="Create a Web Application Launcher",
        description="Create a desktop launcher for a website.",
        epilog="Example:\n  cwl create GitHub https://github.com"
    )

    create_parser.add_argument(
        "name",
        metavar="APP_NAME",
        help="Name of the Web Application"
    )

    create_parser.add_argument(
        "url",
        metavar="WEBSITE_URL",
        help="Website URL (e.g. https://github.com)"
    )

    # List Command Definition

    subparsers.add_parser(
        "list",
        help="List Applications",
        description="Display all website launchers created using CWL.",
        epilog="Example:\n  cwl list"
    )

    # Delete Command Definition

    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a Web Application Launcher",
        description="Remove an existing website application launcher.",
        epilog="Example:\n  cwl delete GitHub"
    )

    delete_parser.add_argument(
        "name",
        metavar="APP_NAME",
        help="Name of the Web Application"
    )

    # Commands/Arguments Working

    args = parser.parse_args()

    if args.command == "create":
        create_app(args.name, args.url)
    elif args.command == "list":
        list_apps()
    elif args.command == "delete":
        delete_app(args.name)
    else:
        interactive_mode()

if __name__ == "__main__":
    main()