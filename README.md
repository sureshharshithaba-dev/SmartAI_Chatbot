
# 🤖 SmartAI Chatbot

### Your Personal AI-Powered Assistant

SmartAI Chatbot is an AI-powered conversational web application built using Python, Streamlit and Google's Gemini API. It helps users get answers to questions, understand complex concepts, learn programming and explore Artificial Intelligence and Machine Learning.

The application provides a simple and interactive interface where users can communicate with an AI assistant in real time.

---

## 🚀 Features

- **AI-Powered Conversations:** Get intelligent responses using Google's Gemini AI.
- **Python Programming Assistance:** Learn Python and understand programming concepts.
- **AI & ML Learning:** Explore Artificial Intelligence, Machine Learning and Deep Learning.
- **Question Answering:** Ask questions and receive clear, informative answers.
- **Chat History:** View previous messages during the active chat session.
- **Clear Chat:** Clear the current conversation with one click.
- **Interactive Interface:** Simple and user-friendly chatbot website.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered response generation |
| Google GenAI SDK | Gemini API integration |
| VS Code | Development environment |

## 📂 Project Structure

```text
SmartAI_Chatbot/
│
├── .streamlit/
│   └── secrets.toml
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
└── .venv/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/SmartAI-Chatbot.git
```

### 2. Navigate to the Project Folder

```bash
cd SmartAI-Chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a Google Gemini API key through Google AI Studio:

https://aistudio.google.com/

Create a `.streamlit/secrets.toml` file and add:

```toml
GEMINI_API_KEY = "YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your actual API key.

### 7. Run the Application

```bash
streamlit run app.py
```

Open the following address in your browser:

```text
http://localhost:8501
```

## 💬 Example Questions

Try asking SmartAI:

- What is Artificial Intelligence?
- Explain Machine Learning with examples.
- Write a Python program to check prime numbers.
- What is Deep Learning?
- Explain the difference between AI and ML.

## 🌐 Deployment

The application can be deployed using **Streamlit Community Cloud**.

Deployment platform:

https://share.streamlit.io/

Add the `GEMINI_API_KEY` in the Streamlit application Secrets settings.

## 🔐 Security

- API keys should be stored securely.
- Never upload `secrets.toml` to GitHub.
- Keep sensitive credentials out of public repositories.

## 🎯 Project Objective

The main objective of SmartAI Chatbot is to develop an accessible AI-powered assistant that helps users learn, explore and understand different technical and general topics through interactive conversations.

## 👩‍💻 Developed By

**Harshitha S**

B.E. Computer Science and Engineering (Artificial Intelligence & Machine Learning)

Passionate about Artificial Intelligence, Machine Learning, Python Programming and building innovative AI-powered applications.

---

⭐ If you find this project interesting, consider giving this repository a star!

**Thank you for visiting SmartAI Chatbot!** 🚀
