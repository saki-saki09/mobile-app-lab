
"""
Main application configuration and UI assembly.
"""

import flet as ft

from mobile_app_lab.core.config import (
    APP_NAME
)

from mobile_app_lab.features.home.view import build_home_view


def configure_page(page: ft.Page) -> None:
    """
    Configures the global properties of the application page.
    """

    page.title = APP_NAME
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.padding = 0


def initialize_app(page: ft.Page) -> None:
    """
    Initializes the application interface.
    """

    configure_page(page)

    page.add(
        build_home_view(page)
    )
