import streamlit as st

from review_agent import review_agent
from seo_agent import seo_agent
from price_agent import price_agent
from marketing_agent import marketing_agent

st.title("Shop Agents")

if st.button("Run agents"):
    with st.spinner("Agents are working..."):
        summary = review_agent()
        description = seo_agent(summary)
        prices = price_agent()
        campaign = marketing_agent(description, prices)

    st.subheader("Reviews")
    st.write(summary)
    st.subheader("Description")
    st.write(description)
    st.subheader("Prices")
    st.write(prices)
    st.subheader("Campaign")
    st.write(campaign)