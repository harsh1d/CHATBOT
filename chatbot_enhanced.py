"""
Enhanced Rule-Based AI Chatbot with Wikipedia & Google Search
Supports predefined responses + intelligent web search for unknown questions
"""

import wikipedia
from googlesearch import search as google_search

def run_chatbot():
    """Main chatbot function with intelligent search capabilities."""
    
    # Knowledge base: Dictionary with intents as keys and responses as values
    knowledge_base = {
        "hello": "Hi there! How can I help you today?",
        "hi": "Hello! Nice to see you!",
        "hey": "Hey! What's up?",
        "good morning": "Good morning! Have a great day ahead!",
        "good evening": "Good evening! Hope you're having a nice day!",
        "how are you": "I'm doing great, thanks for asking! How about you?",
        "what is your name": "I'm a rule-based chatbot created to help you!",
        "who are you": "I'm a simple AI chatbot powered by rules and logic.",
        "help": "I can respond to greetings, answer questions from my knowledge base, or search Wikipedia and Google for information! Try asking me anything!",
        "thank you": "You're welcome! Happy to help!",
        "thanks": "No problem! Glad I could assist!",
        "bye": "Goodbye! It was nice talking to you!",
        "exit": "Exiting chatbot. See you next time!",
        "quit": "Quit command received. Bye!",
        "what can you do": "I can respond to greetings, answer questions, and search Wikipedia & Google for information!",
        "tell me a joke": "Why did the AI go to school? Because it wanted to improve its learning algorithms! 😄",
    }
    
    print("=" * 70)
    print("Welcome to the Enhanced AI Chatbot!")
    print("Now with Wikipedia & Google Search! 🌐")
    print("=" * 70)
    print("Type 'help' for commands or 'exit' to quit.\n")
    
    def search_wikipedia(query):
        """Search Wikipedia for the query"""
        try:
            result = wikipedia.summary(query, sentences=3)
            return f"📖 Wikipedia: {result}"
        except wikipedia.exceptions.DisambiguationError as e:
            try:
                result = wikipedia.summary(e.options[0], sentences=3)
                return f"📖 Wikipedia: {result}"
            except:
                return None
        except wikipedia.exceptions.PageError:
            return None
        except:
            return None
    
    def search_google(query):
        """Search Google for the query"""
        try:
            results = list(google_search(query, num_results=3, advanced=False))
            if results:
                links = "\n  ".join([f"🔗 {url}" for url in results[:2]])
                return f"🔍 Google Search Results:\n  {links}"
            return None
        except:
            return None
    
    def get_smart_response(user_input):
        """Get response from KB, Wikipedia, or Google"""
        
        # Try knowledge base first
        if user_input in knowledge_base:
            return knowledge_base[user_input], "Knowledge Base"
        
        # Try Wikipedia
        wiki_answer = search_wikipedia(user_input)
        if wiki_answer:
            return wiki_answer, "Wikipedia"
        
        # Try Google
        google_answer = search_google(user_input)
        if google_answer:
            return google_answer, "Google"
        
        # Fallback
        fallback = "I couldn't find information about that. Try rephrasing your question or asking something else!"
        return fallback, "Fallback"
    
    # Infinite loop to keep chatbot alive
    while True:
        # Capture and sanitize user input
        user_input = input("You: ").lower().strip()
        
        # Exit conditions
        if user_input in ["exit", "bye", "quit"]:
            exit_message = knowledge_base.get(user_input, "Goodbye!")
            print(f"Bot: {exit_message}\n")
            break
        
        # Ignore empty inputs
        if not user_input:
            print("Bot: Please say something!\n")
            continue
        
        # Get smart response
        response, source = get_smart_response(user_input)
        print(f"Bot: {response}")
        print(f"     [{source}]\n")


if __name__ == "__main__":
    run_chatbot()
