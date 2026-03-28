from gempix import config

def test_config_loads_defaults():
    assert config.OFFER_URL == "https://one.google.com/offer/gemini-pro"
