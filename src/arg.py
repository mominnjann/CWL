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
        description="A Command Line Web Launcher"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"CWL {VERSION}"
    )

    subparsers = parser.add_subparsers(
        dest="command"
    )

    # Create Command Definition

    create_parser = subparsers.add_parser(
        "create",
        help="Create a Web Application Launcher"
    )

    create_parser.add_argument("name", help="Web Application Name")
    create_parser.add_argument("url", help="Website URL")

    # List Command Definition

    subparsers.add_parser(
        "list",
        help="List Applications"
    )

    # Delete Command Definition

    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a Web Application Launcher"
    )

    delete_parser.add_argument("name", help="Web Application name")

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