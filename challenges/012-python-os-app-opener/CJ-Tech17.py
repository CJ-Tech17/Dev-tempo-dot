import os
import subprocess
from urllib.parse import urlparse


def open_path(path, expected_type):
    """Open an existing file or folder using Android."""

    try:
        path = os.path.abspath(os.path.expanduser(path))

        if not os.path.exists(path):
            print("\nError: The selected path does not exist.")
            return

        if expected_type == "file" and not os.path.isfile(path):
            print("\nError: That path is not a file.")
            return

        if expected_type == "folder" and not os.path.isdir(path):
            print("\nError: That path is not a folder.")
            return

        # Let the user choose an application when opening a file.
        command = ["termux-open", path]

        if expected_type == "file":
            command.insert(1, "--chooser")

        result = subprocess.run(command, check=False)

        if result.returncode == 0:
            if expected_type == "folder":
                print(f"\nFolder opening requested: {path}")
                print("Check whether Android opens a compatible file manager.")
            else:
                print(f"\nFile opening request completed: {path}")
        else:
            print("\nError: Android could not open that location.")

    except OSError as error:
        print(f"\nSystem error: {error}")


def open_browser():
    """Open a website using the Android browser."""

    url = input("Enter website URL: ").strip()

    if not url:
        print("\nError: URL cannot be empty.")
        return

    if not url.startswith(("https://", "http://")):
        url = "https://" + url

    parsed_url = urlparse(url)

    if (
        parsed_url.scheme not in ("http", "https")
        or not parsed_url.hostname
        or any(character.isspace() for character in url)
    ):
        print("\nError: Please enter a valid website address.")
        return

    try:
        result = subprocess.run(
            ["termux-open-url", url],
            check=False
        )

        if result.returncode == 0:
            print(f"\nSuccessfully opened: {url}")
        else:
            print("\nError: Could not open the website.")

    except OSError as error:
        print(f"\nSystem error: {error}")


def main():
    """Display the application menu."""

    while True:
        print("\n" + "=" * 35)
        print("       CJ-TECH17 OS APP OPENER")
        print("=" * 35)
        print("1. Open a file")
        print("2. Open a folder")
        print("3. Open a website in browser")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            path = input("Enter file path: ").strip()
            open_path(path, "file")

        elif choice == "2":
            path = input("Enter folder path: ").strip()
            open_path(path, "folder")

        elif choice == "3":
            open_browser()

        elif choice == "4":
            print("\nThank you for using CJ-Tech17 OS App Opener!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
