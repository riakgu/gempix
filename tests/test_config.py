from gempix.config import Config

def test_config_loads_defaults():
    config = Config()
    assert config.OFFER_URL == "https://one.google.com/offer/gemini-pro"
