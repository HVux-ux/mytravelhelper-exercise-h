import json

from mytravelhelper.services.fixture_provider import FixtureProvider


def test_fixture_results_are_json_serializable():
    provider = FixtureProvider()

    results = [
        provider.analyze_review("Phòng sạch."),
        provider.analyze_request("Tìm khách sạn."),
        provider.analyze_topics("Đồ ăn ngon."),
    ]

    for result in results:
        assert result["fixture_data"] is True
        json.dumps(result)


def test_fixture_results_are_marked():
    provider = FixtureProvider()

    assert provider.analyze_review("sample")["fixture_data"]
    assert provider.analyze_request("sample")["fixture_data"]
    assert provider.analyze_topics("sample")["fixture_data"]
