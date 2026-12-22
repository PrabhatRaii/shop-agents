def price_agent():
    our_price = 2499
    competitor_prices = {"ShopA": 2299, "ShopB": 2599, "ShopC": 2399}
    shop = min(competitor_prices, key=competitor_prices.get)
    return f"Our price: Rs {our_price}. Cheapest competitor: {shop} at Rs {competitor_prices[shop]}."