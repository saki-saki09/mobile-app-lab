"""
Main application configuration and UI assembly.
"""

import flet as ft

from mobile_app_lab.core.config import APP_NAME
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

    screen_dimensions = ft.Text(
        value="",
        size=12,
        color=ft.Colors.GREY,
    )

    def update_screen_dimensions(e=None):
        screen_dimensions.value = (
            f"Page Width: {page.width:.0f}px | "
            f"Page Height: {page.height:.0f}px"
        )
        page.update()

    page.on_resize = update_screen_dimensions

    page.add(
        build_home_view(page),
        screen_dimensions,
    )

    update_screen_dimensions()
