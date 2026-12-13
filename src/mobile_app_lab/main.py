
"""
Application entry point for Mobile App Lab.
"""

import flet as ft

from mobile_app_lab.app import initialize_app


def main(page: ft.Page) -> None:
    """
    Starts the application by initializing its interface.
    """

    initialize_app(page)


if __name__ == "__main__":
    ft.run(main)
