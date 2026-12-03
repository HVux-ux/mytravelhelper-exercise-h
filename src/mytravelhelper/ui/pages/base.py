"""Abstract base class for all OOP Streamlit pages."""

from __future__ import annotations

from abc import ABC, abstractmethod

from mytravelhelper.ui.theme import ThemeEngine, theme


class BasePage(ABC):
    """Base page template mounting theme once and rendering structured sections."""

    title: str = ""
    eyebrow: str = "Travel Editorial Intelligence Workspace · Vietnamese-first · Local Hugging Face NLP"
    subtitle: str = ""

    def __init__(self, theme_engine: ThemeEngine = theme) -> None:
        self.theme = theme_engine

    def render_header(self) -> None:
        self.theme.hero(
            title=self.title,
            eyebrow=self.eyebrow,
            subtitle=self.subtitle,
        )

    @abstractmethod
    def render_body(self) -> None:
        """Render page-specific content."""

    def run(self) -> None:
        self.theme.apply(with_animated_bg=False)
        self.render_header()
        self.render_body()
