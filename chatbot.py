"""
Rule-Based AI Chatbot - Project 1
A simple deterministic chatbot using a dictionary-based knowledge base.
Features: Infinite loop, input sanitization, O(1) lookup time.
"""

def run_chatbot():
    """Main chatbot function with rule-based response logic."""
    
    # Knowledge base: Dictionary with intents as keys and responses as values
    # O(1) constant time lookup for efficient response retrieval
    knowledge_base = {
        "hello": "Hi there! How can I help you today?",
        "hi": "Hello! Nice to see you!",
        "hey": "Hey! What's up?",
        "good morning": "Good morning! Have a great day ahead!",
        "good evening": "Good evening! Hope you're having a nice day!",
        "how are you": "I'm doing great, thanks for asking! How about you?",
        "what is your name": "I'm a rule-based chatbot created to help you!",
        "who are you": "I'm a simple AI chatbot powered by rules and logic.",
        "help": "I can respond to greetings and answer basic questions. Try saying 'hello', 'how are you', or ask 'what is your name'!",
        "thank you": "You're welcome! Happy to help!",
        "thanks": "No problem! Glad I could assist!",
        "bye": "Goodbye! It was nice talking to you!",
        "exit": "Exiting chatbot. See you next time!",
        "quit": "Quit command received. Bye!",
        "what can you do": "I can respond to greetings, answer basic questions, and maintain a conversation using rule-based logic!",
        "tell me a joke": "Why did the AI go to school? Because it wanted to improve its learning algorithms! 😄",
    }
    
    print("=" * 60)
    print("Welcome to the Rule-Based AI Chatbot!")
    print("=" * 60)
    print("Type 'help' for a list of commands or 'exit' to quit.\n")
    
    # Infinite loop to keep chatbot alive
    while True:
        # Capture and sanitize user input
        user_input = input("You: ").lower().strip()
        
        # Exit conditions - break out of the loop
        if user_input in ["exit", "bye", "quit"]:
            exit_message = knowledge_base.get(user_input, "Goodbye!")
            print(f"Bot: {exit_message}")
            break
        
        # Ignore empty inputs
        if not user_input:
            print("Bot: Please say something!\n")
            continue
        
        # Use .get() method for O(1) lookup with fallback response
        response = knowledge_base.get(
            user_input,
            "I don't have a response for that. Try 'help' to see what I can do!"
        )
        
        print(f"Bot: {response}\n")


if __name__ == "__main__":
    run_chatbot()
