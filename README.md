# JARVIS AI Voice Assistant

A Python-based AI voice assistant inspired by Iron Man's JARVIS. Talk to JARVIS and hear responses in natural voice.

## Features

✅ **Voice Recognition** - Listens to your spoken commands using your microphone
✅ **AI-Powered Responses** - Generates intelligent replies using OpenAI or Groq API
✅ **Text-to-Speech** - Responds to you with natural-sounding voice
✅ **Offline Mode** - Works with built-in responses if no API key provided
✅ **Easy Setup** - Simple configuration with environment variables

## Requirements

- **Python 3.8+**
- **Microphone** connected to your computer
- **Speakers** for audio output
- **API Key** (optional - for enhanced AI responses)
  - OpenAI API Key: https://platform.openai.com/api-keys
  - OR Groq API Key (free): https://console.groq.com

## Installation

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Install System Dependencies (Windows)

On Windows, you may need to install audio support:

```bash
pip install pyaudio
```

If `pyaudio` installation fails, download the pre-compiled wheel from:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

Or use the alternative (pyttsx3 is included, which has built-in audio):

```bash
pip install --upgrade pyttsx3
```

### Step 3: Configure API Key (Optional)

Copy `.env.example` to `.env`:

```bash
copy .env.example .env
```

Then edit `.env` and add your API key:

- **For OpenAI**: Add your key as `OPENAI_API_KEY=sk-...`
- **For Groq**: Add your key as `GROQ_API_KEY=gsk-...`

If you don't have an API key, JARVIS will use built-in responses.

## Quick Start

Run JARVIS:

```bash
python jarvis.py
```

Then:

1. Wait for "JARVIS online" message with voice output
2. Start speaking after "Listening..." appears
3. JARVIS will respond with voice
4. Say "exit" or "goodbye" to quit

## Example Commands

- "Hello"
- "What is the time?"
- "Tell me a joke"
- "What's the weather?"
- "Goodbye"

## Troubleshooting

### No audio input

- Check microphone is connected and enabled
- Run: `python -m pyaudio` to test audio devices
- Adjust microphone levels in Windows Sound settings

### Speech recognition not working

- Ensure internet connection (Google Speech Recognition requires it)
- Check microphone volume
- Speak clearly and pause between words

### API errors

- Verify your API key is correct in `.env`
- Check you have API credits remaining
- Ensure internet connection

### pyttsx3 issues

- On Windows, pyttsx3 uses system SAPI voices
- Update Windows for better voice options
- Control Panel > Speech Recognition for voice settings

## API Costs

- **OpenAI**: ~$0.002 per request (pay-as-you-go)
- **Groq**: Free tier available (no credit card needed)
- **Offline Mode**: Completely free (limited responses)

## Project Structure

```
todo2/
├── jarvis.py          # Main JARVIS application
├── requirements.txt   # Python dependencies
├── .env.example       # Configuration template
├── .env               # Your configuration (create after copying .env.example)
└── README.md          # This file
```

## How It Works

1. **Listening**: Captures audio from microphone
2. **Recognition**: Converts speech to text using Google Speech Recognition API
3. **Processing**: Sends text to AI API (OpenAI/Groq) or uses local responses
4. **Response**: Gets text response from AI
5. **Speaking**: Converts response to speech using pyttsx3

## Key Features Explained

### Speech Recognition

- Uses Google's free Speech Recognition API
- Automatically adjusts for ambient noise
- 5-second listening timeout

### Text-to-Speech

- Uses Windows SAPI voices via pyttsx3
- Adjustable speed and volume
- Works offline

### AI Integration

- Supports OpenAI (GPT-3.5, GPT-4)
- Supports Groq (Mixtral, open-source models)
- Falls back to local responses if no API available

## Advanced Configuration

Edit settings in `jarvis.py`:

```python
self.engine.setProperty('rate', 150)      # Speech speed (50-300)
self.engine.setProperty('volume', 0.9)    # Volume (0.0-1.0)
self.recognizer.energy_threshold = 4000   # Microphone sensitivity
```

## Get API Keys

### OpenAI

1. Visit https://platform.openai.com/signup
2. Create account and verify email
3. Go to https://platform.openai.com/api-keys
4. Create new secret key
5. Copy to `.env` file

### Groq (Recommended - Free)

1. Visit https://console.groq.com/keys
2. Create account with email
3. Create API key
4. Copy to `.env` file

## Tips & Tricks

💡 For better recognition:

- Speak clearly and slowly
- Minimize background noise
- Use a quality microphone
- Ensure good lighting (helps focus)

💡 For better responses:

- Give more context in your questions
- Ask specific questions
- Use natural language

💡 To customize JARVIS:

- Edit the system prompt in `get_ai_response()`
- Modify startup greeting in `initialize()`
- Add custom commands in `_get_local_response()`

## Future Enhancements

- [ ] Context memory (remember previous conversations)
- [ ] Web search integration
- [ ] Smart home control
- [ ] Calendar integration
- [ ] Email notifications
- [ ] Custom wake word
- [ ] Multiple language support

## License

Free to use and modify

## Troubleshooting Common Issues

| Issue                        | Solution                                                |
| ---------------------------- | ------------------------------------------------------- |
| "No module named 'pyaudio'"  | Install: `pip install pipwin && pipwin install pyaudio` |
| "No audio devices found"     | Check Windows Sound settings, reconnect microphone      |
| "I couldn't understand that" | Speak clearer, reduce background noise                  |
| "API Key invalid"            | Verify key in .env, check it's not expired              |
| "Timeout"                    | Ensure stable internet, try again                       |

---

**Enjoy your JARVIS AI Assistant!** 🤖

For issues or improvements, feel free to modify the code.
