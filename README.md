# 🎬 Modern Cinematic Chatbot UI

A beautiful, interactive web-based interface for the rule-based AI chatbot with smooth animations and a cinematic aesthetic.

## 🌟 Features

- **Modern Dark Theme** - Cinematic gradient background with animated effects
- **Real-time Chat Interface** - Smooth message animations and typing indicators
- **Responsive Design** - Works on desktop, tablet, and mobile devices
- **Advanced Animations** - Gradient shifts, message transitions, and interactive effects
- **Beautiful UI Elements** - Glassmorphism effects, neon glows, and modern styling
- **Auto-scrolling Chat** - Messages automatically scroll to the latest message
- **Dynamic Textarea** - Input box auto-expands as you type
- **Keyboard Support** - Send messages with Enter, new line with Shift+Enter

## 📁 Project Structure

```
├── chatbot.py              # Original rule-based chatbot (CLI)
├── app.py                  # Flask web server
├── test_chatbot.py         # Validation tests
├── templates/
│   └── index.html          # Modern cinematic UI
└── README.md              # This file
```

## 🚀 How to Run

### Option 1: Modern Web UI (Recommended)
```bash
python app.py
```
Then open your browser and go to: **http://localhost:5000**

### Option 2: Original CLI Chatbot
```bash
python chatbot.py
```

## 🎨 UI Features

### Design Elements
- **Gradient Background**: Dynamic purple-to-blue gradient with animated shifts
- **Glassmorphism**: Semi-transparent panels with backdrop blur effects
- **Neon Accents**: Cyan (#00d4ff) and purple (#8a2be2) glowing elements
- **Message Bubbles**: Distinct styling for user vs bot messages
- **Typing Indicator**: Animated loading dots when bot is "thinking"
- **Avatar Icons**: User (👤) and Bot (🤖) visual indicators

### Interactions
- Click the **SEND** button or press **Enter** to send messages
- Press **Shift+Enter** to create a new line in the input
- Smooth animations on message appearance
- Automatic scroll to the latest message
- Disabled state feedback while waiting for responses

## 💬 Chat Commands

Try these commands with the chatbot:
- `hello` - Basic greeting
- `hi` / `hey` - Friendly greetings
- `good morning` / `good evening` - Time-based greetings
- `how are you` - Personal question
- `what is your name` - Bot information
- `help` - List available commands
- `tell me a joke` - Fun interaction
- `bye` / `exit` / `quit` - Exit the chat

## 🎯 Technical Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Modern CSS with animations and gradients
- **Database**: In-memory dictionary (knowledge base)
- **Lookup**: O(1) constant-time using `.get()` method

## 📊 Architecture

```
User Input (HTML Form)
    ↓
JavaScript Event Handler
    ↓
POST /chat API Endpoint
    ↓
Flask Server (app.py)
    ↓
Knowledge Base Lookup (.get() method)
    ↓
JSON Response
    ↓
JavaScript Display
    ↓
Animated Message Bubble
```

## 🔧 Customization

### Change Colors
Edit the color variables in `templates/index.html`:
- `#00d4ff` - Cyan accent
- `#8a2be2` - Purple accent
- `#0f0c29`, `#302b63` - Background gradients

### Add More Intents
Edit the `KNOWLEDGE_BASE` dictionary in `app.py` to add more responses.

### Modify Animations
Adjust the `@keyframes` in the CSS section of `index.html`.

## ✨ Browser Support

- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- Mobile browsers: Full support with responsive design

## 📝 Notes

- No external dependencies for CSS/JS (pure vanilla implementation)
- Server runs on `localhost:5000` by default
- Press `Ctrl+C` to stop the server
- Flask debug mode is enabled for development

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Rule-based chatbot architecture
- ✅ Web server development with Flask
- ✅ RESTful API design
- ✅ Modern HTML/CSS/JavaScript UI patterns
- ✅ Frontend-backend communication
- ✅ Responsive web design
- ✅ CSS animations and transitions
- ✅ Dynamic DOM manipulation

---

**Created for DecodeLabs AI Internship - Project 1**
