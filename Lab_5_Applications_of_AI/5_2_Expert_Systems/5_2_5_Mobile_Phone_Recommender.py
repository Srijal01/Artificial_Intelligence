def get_yes_no(question): 
    while True: 
        answer = input(question + " (yes/no): ").lower().strip() 
        if answer in ['yes', 'no']: 
            return answer == 'yes' 
        print("Please answer with 'yes' or 'no'.") 
def mobile_recommender(): 
    print("Welcome to the Mobile Phone Recommender Expert System\n") 
    photography = get_yes_no("Do you care a lot about camera quality?") 
    gaming = get_yes_no("Do you play heavy games like PUBG or Call of Duty?") 
    battery = get_yes_no("Is long battery life important to you?") 
    budget_friendly = get_yes_no("Is your budget under $300?") 
    brand_preference = input("Do you prefer a specific brand (e.g., Samsung, Apple, Xiaomi)? If not, type 'no': ").strip().lower() 
    print("\nRecommendation:") 
    if photography: 
        print("- You may like a camera-focused phone such as the iPhone 15 Pro, Google Pixel 8, or Samsung Galaxy S23 Ultra.") 
    if gaming: 
        print("- You should consider a gaming phone like ASUS ROG Phone, OnePlus Ace, or iQOO Neo.") 
    if battery: 
        print("- Phones with large batteries like the Samsung M-series or Moto Power series would suit you.") 
    if budget_friendly: 
        print("- Consider budget options like Redmi Note series, Realme Narzo, or Samsung A-series.") 
    if brand_preference != 'no': 
        print(f"- Since you prefer {brand_preference.title()}, check out their latest models in your price range.") 
    if not any([photography, gaming, battery, budget_friendly]) and brand_preference == 'no': 
        print("- It seems you don’t have specific preferences. Visit a store to explore general-purpose phones!") 
    print("\nThanks for using the Mobile Phone Recommender!") 
# Run the system 
mobile_recommender()