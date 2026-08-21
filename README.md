# 🤖 AI Voice Assistant

> **A sleek, interactive voice-controlled desktop assistant built with Flask, JavaScript, Speech Recognition, and Python Text-to-Speech.**

A lightweight AI-style voice assistant that combines a modern web interface with a Python backend to execute useful commands through **voice or text**.

The project features a futuristic animated interface, real-time command processing, browser speech recognition, offline text-to-speech, weather information, web search, system controls, command history, and more.

---

## ✨ Features

### 🎙️ Voice & Text Commands

* 🎤 Voice input using the browser's **Web Speech API**
* ⌨️ Type commands directly into the interface
* 🔊 Text-to-Speech responses using **pyttsx3**
* ⚡ Asynchronous speech processing using Python threading

### 🧠 Built-in Commands

| Command       | Example                       | Action                         |
| ------------- | ----------------------------- | ------------------------------ |
| 🕐 Time       | `time`                        | Returns the current time       |
| 📅 Date       | `date`                        | Returns today's date           |
| 👋 Greeting   | `hello` / `greet`             | Generates a greeting           |
| 🌤️ Weather   | `weather in Bhopal`           | Fetches current weather        |
| 📚 Wikipedia  | `wikipedia Python`            | Searches Wikipedia             |
| 🔎 Google     | `search for Python tutorials` | Opens Google search            |
| ▶️ YouTube    | `open youtube`                | Opens YouTube                  |
| 🌐 Google     | `open google`                 | Opens Google                   |
| 💻 GitHub     | `open github`                 | Opens GitHub                   |
| 📸 Screenshot | `screenshot`                  | Captures a screenshot          |
| 🔊 Volume     | `volume up`                   | Increases system volume        |
| 🔉 Volume     | `volume down`                 | Decreases system volume        |
| 🔇 Mute       | `mute`                        | Toggles system mute            |
| 🧮 Calculator | `calculate 25*4`              | Evaluates an expression        |
| 😂 Joke       | `joke`                        | Tells a random joke            |
| 📰 News       | `news`                        | Displays a random news update  |
| 👋 Exit       | `goodbye`                     | Ends the assistant interaction |

## The backend exposes these commands through a Flask `/process` endpoint and also provides a `/commands` endpoint listing available commands.

## 🎨 Modern User Interface

The frontend is designed to feel like a futuristic AI assistant rather than a traditional web form.

### UI Highlights

* 🌌 Animated gradient background
* 🎙️ Animated voice visualizer
* ✨ Glowing assistant microphone
* 💎 Glassmorphism-style cards
* ⌨️ Animated status messages
* ⚡ Interactive buttons
* 📜 Command history
* 📱 Responsive design
* 🌊 Ripple effects on buttons
* 🎨 Dynamic visual feedback while listening

## The interface includes a central animated assistant visualizer, command input, quick-command buttons, response area, and command-history panel.

## 🛠️ Tech Stack

### Frontend

* **HTML5**
* **CSS3**
* **JavaScript**
* **Font Awesome**
* **Web Speech API**
* **LocalStorage**

### Backend

* **Python**
* **Flask**
* **pyttsx3**
* **SpeechRecognition**
* **Wikipedia API**
* **WeatherAPI**
* **Requests**
* **PyAutoGUI**

### Architecture

```text
┌─────────────────────────────────────────┐
│              Browser UI                 │
│                                         │
│   HTML + CSS + JavaScript               │
│   ┌─────────────┐   ┌──────────────┐    │
│   │ Voice Input │   │ Text Command  │    │
│   └──────┬──────┘   └──────┬───────┘    │
│          └──────────┬──────┘             │
└─────────────────────┼───────────────────┘
                      │
                  HTTP POST
                      │
                      ▼
┌─────────────────────────────────────────┐
│             Flask Backend               │
│                                         │
│          Command Processing              │
│                 │                       │
│     ┌───────────┼────────────┐          │
│     ▼           ▼            ▼          │
│  Utilities   Web APIs    System Control │
│     │           │            │          │
│     └───────────┼────────────┘          │
│                 ▼                       │
│             pyttsx3 TTS                 │
└─────────────────────────────────────────┘
```

---

## 📁 Project Structure

```text
Voice-assistant/
│
├── app.py
├── LICENSE
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

### `app.py`

Handles:

* Flask server
* Command routing
* Text-to-Speech
* Weather requests
* Wikipedia searches
* Google searches
* Website launching
* Screenshots
* Volume controls
* Calculations
* Random jokes/news

The application runs Flask with threaded request handling.

### `index.html`

Provides the assistant interface, including the microphone visualizer, input controls, quick commands, response area, and history panel.

### `style.css`

Controls the futuristic visual design, animations, responsive layout, glassmorphism effects, visualizer, buttons, and command history.

### `script.js`

Handles:

* API communication
* Voice recognition
* Command history
* LocalStorage
* UI animations
* Status updates
* Quick commands
* Ripple effects

Commands are sent to the Flask backend through a `POST /process` request.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Voice-assistant.git
cd Voice-assistant
```

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install flask pyttsx3 SpeechRecognition wikipedia requests pyautogui
```

If your environment requires it for microphone-based Python speech recognition:

```bash
pip install pyaudio
```

> **Note:** Browser voice input in this project primarily uses the Web Speech API, so Chrome or Edge is recommended. The JavaScript explicitly checks for browser speech-recognition support.

### 4. Configure Weather API

The weather feature uses WeatherAPI.

Create your own API key and configure it securely before running the project.

> ⚠️ **Security:** Never commit a real API key directly to GitHub. Use an environment variable or `.env` file instead.

### 5. Run the Application

```bash
python app.py
```

You should see Flask start locally.

Open the displayed local URL in your browser.

---

## 🎤 How to Use

### Voice Mode

1. Open the application in **Chrome or Edge**.
2. Click the 🎤 microphone button.
3. Allow microphone access.
4. Speak a command.
5. The browser converts your speech into text.
6. The command is sent to Flask.
7. Flask processes the command.
8. The assistant displays and speaks the response.

### Text Mode

You can also simply type:

```text
weather in Bhopal
```

or:

```text
calculate 25 * 4
```

and press **Enter** or click the send button.

---

## ⚡ Quick Commands

The interface provides one-click commands for common actions:

```text
Time
Date
Weather
News
Joke
```

These buttons automatically populate and execute the corresponding commands.

---

## 📜 Command History

The assistant maintains a history of your recent commands.

Features include:

* Stores up to **10 commands**
* Displays command timestamps
* Saves history using browser `localStorage`
* Click a previous command to reuse it
* Clear the complete history with one click

The history implementation uses JavaScript `localStorage` for persistence between browser sessions.

---

## 🌦️ Weather Information

You can ask:

```text
weather
```

or:

```text
weather in Delhi
```

The assistant retrieves current weather information including:

* 🌡️ Temperature
* ☁️ Weather condition
* 💧 Humidity
* 💨 Wind speed

The backend uses WeatherAPI for current-weather data.

---

## 🔊 System Controls

The assistant can interact with system-level functionality such as:

```text
volume up
volume down
mute
screenshot
```

Volume handling includes separate logic for Windows and POSIX-based systems.

---

## 🧮 Built-in Calculator

Perform simple calculations directly through commands:

```text
calculate 25 + 15
```

```text
calculate 100 / 4
```

```text
calculate 12 * 8
```

The backend evaluates the supplied expression and returns the result.

> **Security note:** If this project is extended for public/untrusted input, the calculator should be replaced with a safe expression parser instead of directly evaluating arbitrary input.

---

## 🎨 UI & Animation

The project uses a custom visual design built entirely with HTML and CSS.

Some visual effects include:

```text
Animated Background
       ↓
Voice Ripple Animation
       ↓
Glowing Assistant Icon
       ↓
Typing Status Animation
       ↓
Glassmorphism Cards
       ↓
Button Hover Effects
       ↓
Ripple Click Effects
```

## The CSS uses animated gradients, glowing effects, ripple animations, responsive breakpoints, and a Poppins-based interface.

## 📱 Responsive Design

The interface adapts to smaller screens with dedicated responsive styling.

On mobile-sized screens, the project adjusts:

* Header typography
* Voice visualizer size
* Assistant icon
* Quick command spacing
* Command history width

---

## 🧪 Example Commands

Try these after launching the assistant:

```text
hello
```

```text
what is the time
```

```text
what is today's date
```

```text
weather in Bhopal
```

```text
wikipedia artificial intelligence
```

```text
search for machine learning
```

```text
open youtube
```

```text
open github
```

```text
take a screenshot
```

```text
volume up
```

```text
calculate 50 * 25
```

```text
tell me a joke
```

```text
give me the news
```

---

## 🔮 Future Improvements

This project can be extended into a much more powerful personal assistant.

### 🤖 AI Integration

* [ ] Integrate an LLM for natural-language conversations
* [ ] Add context-aware conversations
* [ ] Implement intent classification
* [ ] Support follow-up questions

### 🗣️ Advanced Voice

* [ ] Add Whisper for improved speech recognition
* [ ] Support multiple languages
* [ ] Add wake-word detection
* [ ] Add customizable assistant voices

### 💻 Desktop Automation

* [ ] Launch desktop applications
* [ ] Control music playback
* [ ] Manage files
* [ ] Send emails
* [ ] Open specific applications
* [ ] Add calendar/reminder integration

### 🎨 UI Improvements

* [ ] Add dark/light themes
* [ ] Add customizable assistant personalities
* [ ] Add real-time audio waveform visualization
* [ ] Add richer weather cards
* [ ] Add command suggestions

### 🔐 Security & Architecture

* [ ] Move API keys to environment variables
* [ ] Replace `eval()` with a safe calculator parser
* [ ] Add input validation
* [ ] Add structured command routing
* [ ] Add authentication for remote deployments

---

## 🧠 What I Learned

Building this project helped explore the interaction between **frontend interfaces and Python backend services**.

Key concepts demonstrated:

* Flask REST endpoints
* Browser Web Speech API
* Text-to-Speech with `pyttsx3`
* Asynchronous JavaScript
* HTTP `POST` requests
* JSON communication
* Browser LocalStorage
* DOM manipulation
* CSS animations
* Responsive web design
* Python system automation
* API integration
* Client-server architecture

---

## 🌟 Why This Project?

The goal was to build more than a basic voice-command script.

The project combines:

**Voice → Web Interface → Flask → Command Processing → System/API Action → Voice Response**

into one interactive application.

It demonstrates how web technologies and Python automation can work together to create a practical voice-controlled assistant.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature/new-feature
```

5. Open a Pull Request 🚀

---

## 📄 License

This project is open source and available under the license included in this repository.

---

## 👨‍💻 Author

**Sarthak Verma**

B.Tech CSE (AI & ML)
VIT Bhopal University

---

<div align="center">

### 🤖 Built with Python + Flask + JavaScript

**Turning voice commands into actions.**

⭐ If you found this project interesting, consider giving it a star!

</div>
