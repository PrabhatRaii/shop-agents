reviews = [
    "Sound quality is amazing",
    "Battery drains fast",
    "Great sound and premium look",
    "Battery backup is poor",
]

battery_complaints = 0

for review in reviews:
    if "battery" in review.lower():
        battery_complaints = battery_complaints + 1

print("Total reviews:", len(reviews))
print("Battery complaints:", battery_complaints)