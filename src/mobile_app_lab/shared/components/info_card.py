
"""
Info card component for Mobile App Lab.
"""

import flet as ft


def build_info_card(
    icon_name: str,
    title: str,
    description: str,
) -> ft.Container:

    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Icon(
                    icon=getattr(ft.Icons, icon_name),
                    size=24,
                ),
                ft.Column(
                    controls=[
                        ft.Text(
                            title,
                            size=18,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            description,
                            size=14,
                        ),
                    ],
                    spacing=8,
                    expand=True,
                ),
            ],
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=20,
        border_radius=12,
    )
