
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

    # Remember the initial layout mode.
    is_wide_layout = (
        page.width is not None and page.width >= 1000
    )

    def update_screen_dimensions(e=None):
        nonlocal is_wide_layout

        # Update the displayed screen dimensions.
        width = page.width or 0
        height = page.height or 0

        screen_dimensions.value = (
            f"Page Width: {width:.0f}px | "
            f"Page Height: {height:.0f}px"
        )

        # Determine whether the layout mode has changed.
        new_is_wide_layout = width >= 1000

        if new_is_wide_layout != is_wide_layout:

            # Rebuild the home screen with the new layout.
            page.controls[0] = build_home_view(page)

            is_wide_layout = new_is_wide_layout

        page.update()

    page.on_resize = update_screen_dimensions

    page.add(
        build_home_view(page),
        screen_dimensions,
    )

    update_screen_dimensions()
