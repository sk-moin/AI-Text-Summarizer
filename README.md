# 🧠 AI Text Summarizer 

A simple AI-powered web app that:
- Takes input text
- Generates a concise summary
- Extracts key points
- Detects sentiment
- Returns structured JSON output

Built using **Streamlit + OpenRouter (Free LLMs)**.

---

## 🚀 Demo Features

- ✅ Clean and simple UI
- ✅ Multiple model fallback (robust)
- ✅ Structured output (JSON)
- ✅ Works with free OpenRouter models
- ✅ Error handling for model failures

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python (Requests)
- **LLM API:** OpenRouter
- **Environment:** python-dotenv

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/sk-moin/AI-Text-Summarizer
cd AI-Text-Summarizer
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Add Environment Variables

Create a .env file in the root directory:
```bash
OPENROUTER_API_KEY=your_api_key_here
```

### 4. Run the App
```bash
streamlit run app.py
```

## 🧪 How It Works
- User enters text in the UI
- Backend sends request to OpenRouter API
- Tries multiple models (fallback system):
        - mistralai/mistral-7b-instruct
        - nvidia/nemotron-3-super-120b-a12b:free
        - qwen/qwen3-coder:free
- First successful response is returned
- Output is parsed and displayed in UI

### 📤 Output Format
```bash
{
  "summary": "Short summary of the text",
  "key_points": [
    "Point 1",
    "Point 2"
  ],
  "sentiment": "positive / negative / neutral"
}
```
