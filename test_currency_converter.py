from currency_converter import convert

# Made-up rates, so tests never need the internet and always give the same answer
FAKE_RATES = {"USD": 1.0, "AUD": 1.5, "EUR": 0.9}


def test_usd_to_aud():
    assert convert(100, "USD", "AUD", FAKE_RATES) == 150


def test_same_currency():
    assert convert(100, "AUD", "AUD", FAKE_RATES) == 100


def test_non_USD():
    assert convert(90, "EUR", "AUD", FAKE_RATES) == 150

    
def test_zero_amount():
    assert convert(0, "USD", "EUR", FAKE_RATES) == 0

