"""Streamlit web interface for the currency converter.

Run with:  streamlit run app.py

Reuses the logic from currency_converter.py. This file only handles the web page.
"""

import requests
import streamlit as st

from currency_converter import convert, get_rates, load_history, make_record, save_history

st.title("Currency Converter")


# Streamlit reruns this whole file every time the user changes anything.
# Caching stops it from calling the API on every click: the rates are
# fetched once and reused for an hour (3600 seconds).
@st.cache_data(ttl=3600)
def cached_get_rates():
    """Fetch the latest currency rates from the API and cache them for 1 hour."""
    return get_rates()


# If the API can't be reached, show a friendly message to the user,
# print the technical details to the terminal for the developer,
# and stop drawing the rest of the page.
try:
    rates = cached_get_rates()
except requests.RequestException as e:
    st.error("Error fetching currency rates. Please check your internet connection and try again.")
    print(f"Rate fetch failed: {e}")
    st.stop()

# min_value=0.0 stops negative amounts, so no separate check is needed
amount = st.number_input("Amount", min_value=0.0, value=100.0)

# Sort the currency codes once, then reuse the list for both dropdowns.
# The dropdowns only offer real currencies, so no validation is needed.
# index= sets which currency each dropdown starts on (USD to AUD by default).
currencies = sorted(rates)
from_currency = st.selectbox("From", currencies, index=currencies.index("USD"))
to_currency = st.selectbox("To", currencies, index=currencies.index("AUD"))

history = load_history()

if st.button("Convert"):
    result = convert(amount, from_currency, to_currency, rates)
    st.success(f"{amount:,.2f} {from_currency} = {result:,.2f} {to_currency}")

    history.append(make_record(amount, from_currency, to_currency, result))
    save_history(history)
st.subheader("Conversion History")
if history:
    st.dataframe(history[::-1])  # Show the most recent conversions first
else:
    st.info("No conversions yet. Your conversion history will appear here.")
