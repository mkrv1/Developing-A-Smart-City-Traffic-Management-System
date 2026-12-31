"""Start the Smart City Traffic Management System."""

from traffic_app import menu


def main():
    """Run the application."""
    try:
        menu.show_menu()
    except NotImplementedError as error:
        print(f"Not implemented yet: {error}")


if __name__ == "__main__":
    main()
