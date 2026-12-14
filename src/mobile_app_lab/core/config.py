"""
Configurations for the mobile app lab.
"""

APP_NAME = "Mobile App Lab"
APP_VERSION = "0.1.0"
APP_DESCRIPTION = "A cross-platform mobile application built with Python and Flet."

def is_wide_layout(width: float) -> bool:
    """
    Checks whether the screen qualifies for wide layout.
    """

    return width >= 1000
