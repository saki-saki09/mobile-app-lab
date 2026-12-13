
"""
Home screen for Mobile App Lab.
"""

import flet as ft

from mobile_app_lab.core.config import (
    APP_NAME,
    APP_DESCRIPTION,
)


def build_home_view(page: ft.Page) -> ft.Control:
    """
    Creates and returns the home screen.

    Args:
        page: The current Flet page.

    Returns:
        A Flet control containing the home screen.
    """

    def handle_start_click(e):
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text("Welcome! Your application is working.")
            )
        )

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(
                    icon=ft.Icons.PHONE_ANDROID,
                    size=64,
                ),
                ft.Text(
                    APP_NAME,
                    size=30,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Welcome to your first Flet application!",
                    size=18,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    APP_DESCRIPTION,
                    size=14,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Button(
                    content="Get Started",
                    icon=ft.Icons.ROCKET_LAUNCH,
                    on_click=handle_start_click,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20,
        ),
        expand=True,
        padding=30,
        alignment=ft.Alignment.CENTER,
    )
