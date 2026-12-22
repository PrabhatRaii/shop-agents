# Shop Agents

AI agents that work together for an online store.

- Review agent: finds what customers like and dislike
- SEO agent: writes a product description from the review summary
- Price agent: compares sample competitor prices (plain Python)
- Marketing agent: writes a campaign from the description and prices

Built with Python, the Gemini API (free tier) and Streamlit.

## Run
1. pip install -r requirements.txt
2. Set the GEMINI_API_KEY environment variable
3. python -m streamlit run app.py