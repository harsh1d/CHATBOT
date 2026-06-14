"""
Modern Cinematic Chatbot Web UI with Wikipedia & Google Search + Weather
A beautiful, interactive web interface for the rule-based chatbot
with intelligent search capabilities for unknown questions.
Built with Flask and modern HTML/CSS/JavaScript
"""

from flask import Flask, render_template, request, jsonify, url_for
import wikipedia
from googlesearch import search
import requests
from datetime import datetime
import re
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')

# Knowledge base - same as original chatbot
KNOWLEDGE_BASE = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Nice to see you!",
    "hey": "Hey! What's up?",
    "good morning": "Good morning! Have a great day ahead!",
    "good evening": "Good evening! Hope you're having a nice day!",
    "how are you": "I'm doing great, thanks for asking! How about you?",
    "what is your name": "I'm a rule-based chatbot created to help you!",
    "who are you": "I'm a simple AI chatbot powered by rules and logic.",
    "help": "I can respond to greetings, answer basic questions, and search Wikipedia/Google for unknown questions!",
    "thank you": "You're welcome! Happy to help!",
    "thanks": "No problem! Glad I could assist!",
    "bye": "Goodbye! It was nice talking to you!",
    "exit": "Exiting chatbot. See you next time!",
    "quit": "Quit command received. Bye!",
    "what can you do": "I can respond to greetings, answer basic questions, and search Wikipedia/Google for information!",
    "tell me a joke": "Why did the AI go to school? Because it wanted to improve its learning algorithms! 😄",
}

def get_weather(city):
    """Get current weather for a city using Open-Meteo API"""
    try:
        # Geocode the city name to get coordinates
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        geo_response = requests.get(geo_url, timeout=5)
        geo_data = geo_response.json()
        
        if not geo_data.get('results'):
            return None
        
        location = geo_data['results'][0]
        lat, lon = location['latitude'], location['longitude']
        location_name = f"{location['name']}, {location.get('country', '')}"
        
        # Get weather data
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code,wind_speed_10m,relative_humidity_2m&temperature_unit=celsius"
        weather_response = requests.get(weather_url, timeout=5)
        weather_data = weather_response.json()
        
        if not weather_data.get('current'):
            return None
        
        current = weather_data['current']
        temp = current['temperature_2m']
        humidity = current['relative_humidity_2m']
        wind_speed = current['wind_speed_10m']
        
        # Decode weather code
        weather_codes = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Foggy",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            85: "Slight snow showers",
            86: "Heavy snow showers",
            95: "Thunderstorm",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail",
        }
        
        weather_desc = weather_codes.get(current['weather_code'], "Unknown conditions")
        
        result = f"""🌍 **Weather in {location_name}**

📊 Current Conditions:
   🌡️ Temperature: {temp}°C
   ☁️ Condition: {weather_desc}
   💨 Wind Speed: {wind_speed} km/h
   💧 Humidity: {humidity}%
   
Stay safe and have a great day!"""
        
        return result
    except Exception as e:
        return None

def search_wikipedia(query):
    """Search Wikipedia for the query and return a concise answer"""
    try:
        result = wikipedia.summary(query, sentences=3)
        return f"📖 **From Wikipedia**: {result}"
    except wikipedia.exceptions.DisambiguationError as e:
        try:
            result = wikipedia.summary(e.options[0], sentences=3)
            return f"📖 **From Wikipedia**: {result}"
        except:
            return None
    except wikipedia.exceptions.PageError:
        return None
    except Exception as e:
        return None

def search_google(query):
    """Search Google for the query and return relevant results"""
    try:
        results = list(search(query, num_results=3, advanced=False))
        if results:
            links = "\n".join([f"🔗 {url}" for url in results[:2]])
            return f"🔍 **From Google Search**:\n{links}"
        return None
    except Exception as e:
        return None

def get_smart_answer(user_message):
    """Get answer from knowledge base, Weather, Wikipedia, or Google"""
    
    # First, try knowledge base
    if user_message in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[user_message], "knowledge_base"
    
    # Check if it's a weather query
    weather_keywords = ["weather", "temperature", "rain", "weather", "forecast", "climate", "wheather"]
    city_keywords = ["in ", "at ", "near ", "around "]
    
    is_weather_query = any(keyword in user_message for keyword in weather_keywords)
    has_location = any(keyword in user_message for keyword in city_keywords)
    
    if is_weather_query and has_location:
        # Try to extract city name
        for keyword in city_keywords:
            if keyword in user_message:
                city = user_message.split(keyword)[-1].strip().replace("?", "").strip()
                if len(city) > 0:
                    weather_result = get_weather(city)
                    if weather_result:
                        return weather_result, "weather"
    
    # If not weather, try Wikipedia
    wiki_answer = search_wikipedia(user_message)
    if wiki_answer:
        return wiki_answer, "wikipedia"
    
    # If Wikipedia fails, try Google Search
    google_answer = search_google(user_message)
    if google_answer:
        return google_answer, "google"
    
    # If all fail, return fallback response
    fallback = "I couldn't find information about that. Could you try rephrasing your question or asking something else?"
    return fallback, "fallback"

@app.route('/')
def index():
    """Serve the main chatbot page"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Process user input and return bot response with intelligent search"""
    data = request.json
    user_message = data.get('message', '').lower().strip()
    
    # Validation
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    # Get smart answer (KB, Weather, Wikipedia, or Google)
    bot_response, source = get_smart_answer(user_message)
    
    # Check for exit commands
    is_exit = user_message in ["exit", "bye", "quit"]
    
    return jsonify({
        'user_message': user_message,
        'bot_response': bot_response,
        'source': source,
        'is_exit': is_exit,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("🎬 Modern Cinematic Chatbot UI with Smart Search + Weather Starting...")
    print("📍 Open your browser and go to: http://localhost:5000")
    print("💡 Ask me anything - I'll search Wikipedia, Google & provide weather info!")
    print("Press Ctrl+C to stop the server\n")
    app.run(debug=True, use_reloader=False)
