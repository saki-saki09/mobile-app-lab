
"""
Home screen for Mobile App Lab.
"""

import flet as ft

from mobile_app_lab.core.config import (
    APP_NAME,
    APP_DESCRIPTION,
    is_wide_layout,
)

from mobile_app_lab.shared.components.info_card import build_info_card


def build_home_view(page: ft.Page) -> ft.Control:
    """
    Creates and returns the responsive home screen.
    """

    def handle_start_click(e: ft.Event[ft.Button]) -> None:
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text(
                    "Welcome! Your application is working."
                )
            )
        )

    welcome_section = ft.Column(
        controls=[
            ft.Icon(
                icon=ft.Icons.PHONE_ANDROID,
                size=64,
            ),
            ft.Text(
                APP_NAME,
                size=30,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER,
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
    )

    info_section = ft.Column(
        controls=[
            build_info_card(
                "CODE",
                "Learn Python",
                "Build your programming skills with Python.",
            ),
            build_info_card(
                "PHONE_ANDROID",
                "Mobile Development",
                "Create cross-platform mobile applications.",
            ),
        ],
        spacing=16,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    # Choose the layout according to available screen width.
    if is_wide_layout(page.width or 0):
        main_content = ft.Row(
            controls=[
                ft.Container(
                    content=welcome_section,
                    expand=55,
                    alignment=ft.Alignment.CENTER,
                ),
                ft.Container(
                    content=info_section,
                    expand=45,
                ),
            ],
            spacing=40,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

    else:
        main_content=ft.Column(
            controls=[
                welcome_section,
                info_section,
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=30,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )

    return ft.Container(
        content=ft.Container(
            content = main_content,
            max_width = 1200,
            width = float("inf"),
            padding = 30,
        ),
        expand = True,
        alignment = ft.Alignment.CENTER,
    )
