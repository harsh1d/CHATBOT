# 🌐 Enhanced Chatbot with Web Search

## Overview

Your chatbot now has **intelligent search capabilities!** When it doesn't know the answer, it automatically searches:
1. **Knowledge Base** - Pre-defined responses (fastest)
2. **Wikipedia** - Comprehensive information (accurate)
3. **Google Search** - Web results (extensive)

---

## 🚀 How to Use

### Option 1: Web UI (Recommended)
```bash
python app.py
# Then open: http://localhost:5000
```

### Option 2: Enhanced CLI
```bash
python chatbot_enhanced.py
```

### Option 3: Original CLI (no search)
```bash
python chatbot.py
```

---

## 💬 Examples

### Knowledge Base Response
```
You: hello
Bot: Hi there! How can I help you today?
     [📚 Knowledge Base]
```

### Wikipedia Search
```
You: what is machine learning
Bot: 📖 From Wikipedia: Machine learning is a branch of artificial 
     intelligence...
     [📖 Wikipedia]
```

### Google Search
```
You: how does photosynthesis work
Bot: 🔍 From Google Search:
     🔗 https://example.com/photosynthesis
     🔗 https://example.com/biology-guide
     [🔍 Google Search]
```

### Fallback Response
```
You: random gibberish xyz
Bot: I couldn't find information about that...
     [❓ Fallback]
```

---

## 🔧 Requirements

### Python Libraries
```
Flask              - Web framework
wikipedia          - Wikipedia API
googlesearch-python - Google search
requests           - HTTP requests
```

### Installation
```bash
pip install flask wikipedia googlesearch-python requests
```

---

## 📊 Source Priority

The chatbot searches in this order:

```
1. Knowledge Base (instant) ✓
   ↓ (not found)
2. Wikipedia (2-3 seconds)
   ↓ (not found)
3. Google Search (2-5 seconds)
   ↓ (not found)
4. Fallback Message (instant)
```

---

## ⚙️ API Details

### Wikipedia Search
- **What it does**: Searches Wikipedia for the query
- **Speed**: 2-3 seconds
- **Accuracy**: High (curated content)
- **Limitation**: Only works if page exists

### Google Search
- **What it does**: Searches Google and returns URLs
- **Speed**: 2-5 seconds
- **Accuracy**: Variable (depends on relevance)
- **Limitation**: Returns links, not full content

### Knowledge Base
- **What it does**: Instant dictionary lookup
- **Speed**: < 1 millisecond (O(1))
- **Accuracy**: 100% (pre-defined)
- **Limitation**: Only 16 pre-defined responses

---

## 🎯 Features

### Smart Fallback
- If Wikipedia fails, tries Google
- If Google fails, shows friendly message
- Errors are handled gracefully

### Source Attribution
- Each response shows where it came from
- Icons indicate source type:
  - 📚 Knowledge Base
  - 📖 Wikipedia
  - 🔍 Google Search
  - ❓ Fallback

### Auto-Detection
- Automatically chooses best source
- No manual configuration needed
- Seamless experience

---

## 🌍 Example Queries to Try

### Knowledge Base Queries
```
hello
how are you
what is your name
help
tell me a joke
```

### Wikipedia Queries
```
what is artificial intelligence
who was albert einstein
what is climate change
how does photosynthesis work
what is quantum computing
```

### Google Queries
```
latest news in technology
how to learn machine learning
best practices for web development
python programming tutorial
artificial intelligence applications
```

---

## ⚠️ Limitations & Notes

### Wikipedia Search
- Works best for general knowledge topics
- May fail for very niche topics
- Returns only first 3 sentences
- Handles disambiguation automatically

### Google Search
- Returns only URLs, not full content
- Limited to 3 results per query
- May take 2-5 seconds
- Requires internet connection

### General
- Requires internet connection
- Response time varies (1-10 seconds depending on source)
- Some queries may not find results

---

## 🔧 Troubleshooting

### Q: Search is too slow
**A**: Wikipedia/Google searches take 2-5 seconds. This is normal. Consider using knowledge base for frequent queries.

### Q: "No such module" error
**A**: Install missing libraries:
```bash
pip install wikipedia googlesearch-python
```

### Q: Wikipedia search not working
**A**: 
1. Check internet connection
2. Try different keywords
3. The topic might not exist on Wikipedia

### Q: Google search not working
**A**:
1. Check internet connection
2. Try simpler keywords
3. Google may be blocking requests (try again later)

---

## 🎓 How It Works (Technical)

### Web UI Flow
```
User Question
    ↓
POST /chat endpoint
    ↓
Check Knowledge Base (.get())
    ├─ Found? → Return + source
    └─ Not found? → Continue
    ↓
Try Wikipedia search
    ├─ Found? → Return + source
    └─ Not found? → Continue
    ↓
Try Google search
    ├─ Found? → Return + source
    └─ Not found? → Continue
    ↓
Return Fallback message
    ↓
Return JSON with source
    ↓
JavaScript displays message + source badge
```

### CLI Flow
```
Input question
    ↓
Sanitize (.lower().strip())
    ↓
Check Knowledge Base
    ├─ Found? → Print + source
    └─ Not found? → Continue
    ↓
Try Wikipedia
Try Google
Try Fallback
    ↓
Print response + source
    ↓
Loop continues
```

---

## 🚀 Customization

### Add More Knowledge Base Entries
Edit `app.py` or `chatbot_enhanced.py`:

```python
KNOWLEDGE_BASE = {
    "your question": "your answer",
    # ... more entries
}
```

### Change Search Order
Modify `get_smart_answer()` in `app.py`:

```python
def get_smart_answer(user_message):
    # Change search order here
    # Try Google first, then Wikipedia, then KB
```

### Adjust Wikipedia Summary Length
Change `sentences=3` to different number:

```python
result = wikipedia.summary(query, sentences=5)  # More detailed
```

### Limit Google Results
Change `num_results=3` to different number:

```python
results = list(search(query, num_results=5))  # More results
```

---

## 📈 Performance Tips

1. **Add more knowledge base entries** - Fastest responses
2. **Use specific keywords** - Better search results
3. **Ask in English** - Better support
4. **Cache responses** - Save frequent searches (advanced)

---

## 🔒 Privacy Notes

- Queries are sent to Wikipedia and Google
- No data is stored or logged
- Standard privacy applies
- Consider privacy settings on your network

---

## 🎯 Next Steps

### Easy Enhancements
- [ ] Add more knowledge base responses
- [ ] Add response caching
- [ ] Add confidence scoring
- [ ] Add custom Wikipedia language

### Medium Enhancements
- [ ] Add DuckDuckGo as alternative
- [ ] Add Bing search support
- [ ] Add news search
- [ ] Add image search

### Advanced Enhancements
- [ ] Add NLP for better intent matching
- [ ] Add response summarization
- [ ] Add multi-language support
- [ ] Add voice input/output

---

## 📚 Related Files

- `app.py` - Flask web server with search
- `chatbot_enhanced.py` - CLI with search
- `chatbot.py` - Original CLI (no search)
- `templates/index.html` - Web UI with source display
- `test_chatbot.py` - Original tests

---

## 🎬 What Changed

### Updated Files
- ✅ `app.py` - Added Wikipedia & Google search
- ✅ `templates/index.html` - Shows source badges
- ✅ Header message updated

### New Files
- ✅ `chatbot_enhanced.py` - CLI with search

### Original Files (Unchanged)
- ✅ `chatbot.py` - Original CLI still available
- ✅ `test_chatbot.py` - Original tests

---

## ✨ Features Summary

| Feature | Knowledge Base | Wikipedia | Google | Fallback |
|---------|---|---|---|---|
| Speed | <1ms | 2-3s | 2-5s | <1ms |
| Accuracy | 100% | High | Medium | Low |
| Coverage | 16 items | Millions | Billions | Fallback |
| Best for | Common questions | General knowledge | Current info | Unknown |
| Requires internet | ❌ | ✅ | ✅ | ❌ |

---

## 🎉 Enjoy Your Enhanced Chatbot!

Your chatbot is now much more powerful! It can:
- ✅ Answer predefined questions instantly
- ✅ Search Wikipedia for information
- ✅ Search Google for links and results
- ✅ Show you where each answer came from
- ✅ Gracefully handle errors

**Ready to try it?**
```bash
python app.py
```

Then ask it anything! 🤖🌐✨

---

**Created for DecodeLabs AI Internship - Project 1 (Enhanced)**
