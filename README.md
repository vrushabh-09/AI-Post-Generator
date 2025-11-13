# 🧠 AI Post Generator

> **Research. Summarize. Post.**
>
> Turn any topic, trend, or research idea into viral **LinkedIn** and **Twitter** posts with one click.
>
> Powered by **Google Gemini** and **Tavily Web Search**, this app combines real-time insights and AI creativity to craft professional, engaging, and concise social media content.

---

![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Gemini_2.0_Flash-4285F4?logo=google&logoColor=white)
![Tavily](https://img.shields.io/badge/Web%20Search-Tavily-2E8B57?logo=search&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 🌟 Overview

The **AI Post Generator** helps content creators, marketers, and professionals convert any research topic or trend into ready-to-publish social media posts.

It automatically performs web research, summarizes findings, and writes optimized posts for LinkedIn and Twitter (X) — all within a sleek Streamlit interface.
💬 Simply enter a topic, choose tone, and let AI do the rest.

---

## ✨ Key Features

* ✅ **Smart Research Integration** — Uses Tavily API to gather top web insights.
* ✅ **AI-Powered Summaries** — Generates concise and meaningful overviews with Gemini AI.
* ✅ **Social Post Generation** — Creates both LinkedIn and Twitter posts with tailored tone.
* ✅ **Tone Customization** — Choose between **Professional**, **Engaging**, **Inspiring**, or **Casual**.
* ✅ **Modern UI** — Gradient background, smooth animations, and responsive layout.
* ✅ **One-Click Downloads** — Instantly download AI-generated content as `.txt` files.

---

## 🧠 Tech Stack

| Layer | Technology |
| :---: | :---: |
| **Frontend/UI** | Streamlit |
| **AI Models** | Gemini 2.0 Flash |
| **Web Search** | Tavily API |
| **Environment Handling** | python-dotenv |
| **Language** | Python 3.11+ |

---

## 🧩 Architecture

```mermaid
graph TD
    A["User Input 🔍"] --> B["Streamlit Frontend 🖥️"]
    B --> C["Tavily Web Search 🌐"]
    C --> D["Gemini API 🤖"]
    D --> E["Summarizer Agent 🧠"]
    E --> F1["LinkedIn Post Generator 💼"]
    E --> F2["Twitter Post Generator 🐦"]
    F1 --> G["Downloadable LinkedIn Text 📘"]
    F2 --> H["Downloadable Twitter Text 📱"]
    E --> I["Summary Display 📄"]
````

-----

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone [https://github.com/](https://github.com/)<your-username>/ai-post-generator.git
cd ai-post-generator
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a **`.env`** file in the project root:

```bash
TAVILY_API_KEY=your_tavily_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

### 5️⃣ Run the Application

```bash
streamlit run app.py
```

-----

## 💬 How to Use

1.  **Run the app** → open `http://localhost:8501`.
2.  **Enter a topic** — e.g., “AI in Education 2025”.
3.  **Select tone** — Professional, Inspiring, Engaging, or Casual.
4.  **Choose mode** — Summarize, LinkedIn only, Twitter only, or All.
5.  **Click Generate 🚀** — AI will research, summarize, and craft posts.

-----

## 🧠 Example Output

> 🔍 **Input:**
> “Impact of Artificial Intelligence in Healthcare 2025”

> 📘 **LinkedIn Post (Professional):**
> 🌟 The healthcare industry is being revolutionized by AI in 2025\!
>
> From predictive diagnostics to personalized treatments, technology is reshaping how care is delivered.
>
> Let’s embrace innovation responsibly to ensure AI enhances human well-being.
>
> 💬 What’s your take on AI’s role in healthcare?
>
> \#AI \#Healthcare \#Innovation

> 🐦 **Twitter Post (Engaging):**
> AI is reshaping healthcare — faster diagnostics, smarter predictions, and improved patient outcomes.
>
> The future of medicine is data-driven 🧠💉
>
> \#AI \#HealthTech \#Future

-----

## 📁 Project Structure

```bash
ai-post-generator/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env                # API keys (ignored by Git)
├── README.md           # Documentation
└── assets/             # Optional: store images or visuals
```

-----

## 🛡️ Error Handling

| Issue | Handled by |
| :---: | :---: |
| Missing API keys | Streamlit error and stop execution |
| Tavily API failure | Returns fallback message |
| Gemini API overload | Retries with exponential backoff |
| Long text | Automatically truncated for performance |
| Empty input | Displays warning to user |

-----

## 🎨 UI Highlights

  * 🌈 Elegant gradient background
  * ⚡ Hover animations on buttons
  * 🎭 Tone selector with emojis
  * 💾 Download buttons for each post
  * 🧍‍♂️ Footer credit with subtle branding

-----

## 🔮 Future Roadmap

🚧 **Planned Enhancements:**

  * 🧠 Integration with OpenAI or Claude for comparative generation
  * 📊 Post analytics & engagement predictor
  * 🗓️ Scheduled post publishing
  * 🌍 Multi-language support
  * 💾 Export results as PDF or CSV

-----

## 🧑‍💻 Developer

| Information | Details |
| :---: | :---: |
| **Name** | 👤 Vrushabh Patil |
| **Role** | 🎯 AI & Software Developer – Specializing in Generative AI, Web Apps, and Intelligent Automation |
| **Email** | 📧 vrushabhpatil97711@gmail.com |
| **Links** | [🔗 LinkedIn](https://www.linkedin.com/in/patilvrushabh/)

-----

## 🪪 License

This project is licensed under the **MIT License** — free to use, modify, and distribute with attribution.

-----

## ⭐ Acknowledgments

Special thanks to the amazing tools that made this project possible:

  * Google Generative AI SDK
  * Tavily Web Search API
  * Streamlit Framework
  * Python-dotenv

<!-- end list -->

```
```
