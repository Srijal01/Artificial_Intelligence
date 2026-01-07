import re 
import nltk 
from nltk.stem import WordNetLemmatizer 
import tkinter as tk 
from tkinter import scrolledtext 
# Download WordNet if not already installed 
nltk.download('wordnet') 
nltk.download('omw-1.4') 
lemmatizer = WordNetLemmatizer() 
# Dictionary-based rule engine: pattern -> response 
rules = { 
    r"(hi|hello|hey|good morning|good afternoon|good evening)": "Hello! How can I assist you today?", 
    r"(your name|who are you)": "I am SmartBot, your friendly assistant.", 
    r"(how are you|how is it going)": "I'm just a bunch of code, but I'm functioning perfectly! How about you?", 
    r"(weather|temperature|rain|sunny|forecast)": "I can't fetch real-time weather, but it looks nice outside!", 
    r"(time|current time|what time is it)": None,  # special handler for time 
    r"(help|what can you do)": "I can chat with you, answer basic questions, and tell you the time!", 
    r"(bye|exit|quit|goodbye)": "Goodbye! Have a great day!" 
} 
def preprocess_input(user_input): 
    # Lowercase 
    user_input = user_input.lower() 
    # Tokenize and lemmatize 
    tokens = nltk.word_tokenize(user_input) 
    lemmas = [lemmatizer.lemmatize(token) for token in tokens] 
    # Reconstruct sentence for matching 
    return " ".join(lemmas) 
def match_rule(user_input): 
    # Try to find a matching rule based on regex 
    for pattern, response in rules.items(): 
        if re.search(pattern, user_input): 
            return response 
    return None 
def generate_response(user_input): 
    processed_input = preprocess_input(user_input) 
    response = match_rule(processed_input) 
    if response is None: 
        # Check if user asked for time (special case) 
        if re.search(r"time|current time|what time is it", processed_input): 
            from datetime import datetime 
            return f"The current time is {datetime.now().strftime('%H:%M:%S')}." 
        else: 
            return "I'm sorry, I didn't understand that. Can you try asking differently?" 
    elif response == "Goodbye! Have a great day!": 
        return response 
    else: 
        return response 
# GUI Setup 
class ChatbotGUI: 
    def __init__(self, root): 
        self.root = root 
        self.root.title("SmartBot Chatbot") 
        self.root.geometry("500x400") 
        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled') 
        self.chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True) 
        self.entry = tk.Entry(root, font=("Arial", 14)) 
        self.entry.pack(padx=10, pady=10, fill=tk.X) 
        self.entry.bind("<Return>", self.on_enter_pressed) 
        self.send_button = tk.Button(root, text="Send", command=self.on_enter_pressed) 
        self.send_button.pack(pady=(0,10)) 
        self.display_message("SmartBot", "Hello! I'm SmartBot. How can I help you?") 
    def display_message(self, sender, message): 
        self.chat_area.config(state='normal') 
        self.chat_area.insert(tk.END, f"{sender}: {message}\n") 
        self.chat_area.config(state='disabled') 
        self.chat_area.yview(tk.END) 
    def on_enter_pressed(self, event=None): 
        user_message = self.entry.get().strip() 
        if user_message == "": 
            return 
        self.display_message("You", user_message) 
        self.entry.delete(0, tk.END) 
        response = generate_response(user_message) 
        self.display_message("SmartBot", response) 
        # Close app on goodbye 
        if response == "Goodbye! Have a great day!": 
            self.root.after(2000, self.root.destroy) 
# Run the chatbot GUI 
if __name__ == "__main__": 
    root = tk.Tk() 
    chatbot_gui = ChatbotGUI(root) 
    root.mainloop()