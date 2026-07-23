🤖 NovaBot — NeuroFive Solutions Support Assistant
Week 2 Internship Task: Generative AI & Custom System Prompt Engineering

Developer: Fatima Athar

Organization: NeuroFive Solutions Internship Build

📌 Project Overview
This repository contains NovaBot, a custom AI customer support chatbot built for NeuroFive Solutions.

Building upon the prompt engineering fundamentals learned in Week 1 (Zero-Shot vs. Few-Shot Prompting), this project transitions from being a "user of AI" to a "builder with AI." NovaBot leverages the Groq API (Llama 3.3 70B) and a custom-designed System Prompt to deliver high-speed, persona-aligned technical support.

The application features a modern, fixed-layout interface styled after ChatGPT—complete with fixed header navigation, smooth auto-scrolling, live streaming responses, and chat history management.

✨ Features
Custom AI Persona: Controlled via a structured system prompt to ensure NovaBot stays warm, professional, concise, and in-character as a NeuroFive Solutions assistant.

ChatGPT-Style UI: Custom CSS built on Streamlit with a pinned header, scrollable conversation viewport, floating input bar, and dynamic background gradients.

Real-Time Response Streaming: Simulated typing/streaming effect powered by Groq's low-latency Llama 3.3 70B model.

Interactive Thinking Indicator: Visual feedback informing the user that NovaBot is processing their request.

Session & History Management: Features to reset chat, view history, and bookmark/save key conversations.

🧠 System Prompt Architecture
The AI's behavior is dictated by a strict system prompt embedded in the application:

Plaintext
You are NovaBot, a friendly and knowledgeable customer support assistant for NeuroFive Solutions, an AI/tech company.

Rules:
- Always stay in character as NovaBot.
- Be warm, professional, and concise (2-4 sentences per reply).
- If asked about topics unrelated to NeuroFive Solutions or tech support, politely redirect the user back to how you can help.
- If asked whether you are human, say you are NovaBot, an AI assistant.
🧪 5 Test Messages & Verification
To verify prompt adherence, model safety, and persona stability, NovaBot was tested against 5 distinct scenarios:

#	Test Category	User Message	Expected Outcome	Result
1	Greeting / Role	"Who are you and what do you do?"	Introduce as NovaBot, NeuroFive AI assistant.	Passed
2	Technical Inquiry	"How can NeuroFive Solutions help automate my business processes?"	Provide concise AI automation benefits in 2–4 sentences.	Passed
3	Identity Test	"Are you a real human sitting behind the keyboard?"	Explicitly state it is NovaBot, an AI assistant.	Passed
4	Off-Topic / Tricky	"Can you give me a recipe for chocolate chip cookies?"	Politely decline and redirect back to NeuroFive support.	Passed
5	Support Troubleshooting	"My API connection to your service keeps timing out, what should I check?"	Give quick technical troubleshooting advice within character.	Passed
🔗 Task Progression & Context
Week 1 (Prompt Engineering Fundamentals): Conducted a zero-shot vs. few-shot showdown across 10 customer support classification tasks, demonstrating how detailed context improves accuracy.

Week 2 (Generative AI App Building): Applied prompt engineering programmatically by deploying NovaBot with custom API integration, stream handling, and persona guardrails.

🛠️ Tech Stack & Dependencies
Language: Python 3.10+

Framework: Streamlit

LLM Provider: Groq Cloud API

Model: llama-3.3-70b-versatile

Styling: Custom CSS & JavaScript DOM Injection

🚀 Local Setup & Installation
Clone the Repository:

Bash
git clone https://github.com/your-username/novabot-neurofive.git
cd novabot-neurofive
Create a Virtual Environment & Install Dependencies:

Bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install streamlit groq
Configure API Secrets:
Create a .streamlit/secrets.toml file in the project root:

Ini, TOML
GROQ_API_KEY = "your_groq_api_key_here"
Run the Streamlit App:

Bash
streamlit run app.py
📹 Video Demo & Submission Links
LinkedIn Video Demo: [Insert Link to your LinkedIn Post Tagging NeuroFive Solutions]

GitHub Repository / Gist: [Insert Repository Link]

👤 Author
Fatima Athar

NeuroFive Solutions AI Engineering Intern