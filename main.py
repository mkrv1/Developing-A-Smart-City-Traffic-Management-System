"""Start the Smart City Traffic Management System."""

from traffic_app import menu


def main() -> None:
    """Run the application."""
    try:
        menu.show_menu()
    except ValueError as error:
        print(f"Could not start: {error}")


if __name__ == "__main__":
    main()
