def ask_chatbot(user_input):
    user_input = user_input.lower()

    if "parking" in user_input:
        return "Parking availability depends on time. Try checking prediction above."

    elif "best time" in user_input:
        return "Best parking time is usually early morning or late evening."

    elif "traffic" in user_input:
        return "Traffic is usually high between 9 AM–11 AM and 5 PM–8 PM."

    elif "hello" in user_input or "hi" in user_input:
        return "Hello! I am your Smart Parking Assistant 🚗"

    elif "help" in user_input:
        return "You can ask about parking, traffic, or best time to park."

    else:
        return "Sorry, I didn't understand. Try asking about parking or traffic."