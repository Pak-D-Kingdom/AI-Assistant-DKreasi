from app.layers.l4_business.prompts import get_l4_system_prompt


def test_l4_prompt_requires_official_confirmation_for_travel_and_projects():
    prompt = get_l4_system_prompt("Travel Amanah", "Umrah & Haji")

    assert "Jangan menjanjikan keberangkatan" in prompt
    assert "biaya final" in prompt
    assert "Customer Service resmi" in prompt
