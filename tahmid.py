import re, random
from colorama import Fore, init
init(autoreset=True)
destination = {
    "Beaches": ["Goa", "Maldives", "Bali", "Phuket", "Hawaii","Cox's Bazar"
    ],
    "Mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas", "Andes", "Dolomites"
    ],
    "Cities": ["Paris", "New York", "Tokyo", "London", "Dubai", "Toronto", "Abu Dhabi", "Singapore", "Dhaka", "Istanbul", "Rome", "Barcelona",],
}
jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "Why do travellers always feel cold? Because they are surrounded by fans!"
    
]
def normalize_input(text):
    return re.sub(r"\s", "  ", text.strip().lower())
def get_recommend():
    print(Fore.CYAN + "TravelBot: What type of destination do you prefer? (Beaches, Mountains, Cities)")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)
    if preference in destination:
        suggestion = random.choice(destination[preference])
        print(Fore.CYAN + f"TravelBot: I suggest you visit {suggestion}. It's a wonderful place!")
        print(Fore.CYAN + "TravelBot: Do you like this recommendation? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()
        if answer == "yes":
            print(Fore.CYAN + "TravelBot: Great! Have a fantastic trip!")
        elif answer == "no":
            print(Fore.CYAN + "TravelBot: No worries! Let's try again.")
            get_recommend()
        else:
            print(Fore.CYAN + "TravelBot: I didn't understand that. Let's try again.")
            get_recommend()
    else:
        print(Fore.CYAN + "TravelBot: Sorry, I don't have recommendations for that type. Please choose from Beaches, Mountains, or Cities.")
        get_recommend()
    show_help()
def packing_tips():
    print(Fore.CYAN + "TravelBot:Where to?")
    destination = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You: ")
    print(Fore.GREEN + f"TravelBot: For a trip to {destination} for {days} days, consider packing the following items:")
    print(Fore.GREEN + "- Clothes suitable for the weather")
    print(Fore.GREEN + "- Bring Chargers and Adapters")
    print(Fore.GREEN + "- Check weather forecast")
def tell_joke():
    print(Fore.CYAN + "TravelBot: Here's a travel-related joke for you:")
    joke = random.choice(jokes)
def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore. GREEN + "- suggest a travel destination (say 'recommendation')")
    print(Fore. GREEN + "- provide packing tips (say 'packing")
    print(Fore. GREEN + "- tell a travel-related joke (say 'joke')")
    print(Fore. GREEN + "- exit the chat (say 'exit')\n")
def chat():
    print(Fore.CYAN + "TravelBot: Hello! I'm your travel assistant. How can I help you today?")
    name = input(Fore.YELLOW + "Your name: ")
    print(Fore.CYAN + f"TravelBot: Nice to meet you, {name}! What would you like to do?")
    show_help()
    


    while True:

        user_input = input(Fore.YELLOW + f"{name}: ")

        user_input = normalize_input(user_input)


        if "recommend" in user_input or "suggest" in user_input:

            recommend()

        elif "pack" in user_input or "packing" in user_input:

            packing_tips()

        elif "joke" in user_input or "funny" in user_input:

            tell_joke()

        elif "help" in user_input:

            show_help()

        elif "exit" in user_input or "bye" in user_input:

            
            print(Fore.CYAN + "TravelBot: Safe travels! Goodbye!")

        break

    else:

        print(Fore.RED + "TravelBot: Could you rephrase?")

        # Run the chatbot

if __name__ == "__main__":

        chat()


