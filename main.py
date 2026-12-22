from review_agent import review_agent
from seo_agent import seo_agent

from price_agent import price_agent
from marketing_agent import marketing_agent

summary = review_agent()
print("REVIEWS:\n", summary)

description = seo_agent(summary)
print("DESCRIPTION:\n", description)

prices = price_agent()
print("PRICES:\n", prices)
print("CAMPAIGN:\n", marketing_agent(description, prices))