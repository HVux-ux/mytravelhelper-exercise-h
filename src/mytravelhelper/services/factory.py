from mytravelhelper.config import get_settings
from mytravelhelper.services.fixture_provider import FixtureProvider
from mytravelhelper.services.analysis_service import AnalysisService


def get_analysis_provider():
    settings = get_settings()

    if settings.provider == "fixture":
        return FixtureProvider()

    if settings.provider == "real":
        return AnalysisService()

    raise ValueError(f"Unsupported provider: {settings.provider}")
