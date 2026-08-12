# 🤖 Automated Copywriting & Tone Transformer

A Python-based Generative AI application that automatically transforms raw product descriptions into professional marketing copy tailored to different platforms and tones.

This project was developed as **Project 2** during the **Generative AI Internship at DecodeLabs**.

## 📌 Project Objective

The goal of this project is to build an automated copywriting system that accepts user-defined variables such as:

* Product Name
* Product Description
* Platform
* Tone
* Temperature
* Top-P

These inputs are dynamically inserted into a prompt template and sent to a Gemini Generative AI model to generate customized marketing content.

The project demonstrates dynamic prompt compilation, text generation, and inference parameter tuning.

## ✨ Features

* 📝 Accepts custom product names
* 📄 Accepts product descriptions
* 📱 Supports multiple platforms:

  * LinkedIn
  * Instagram
  * Email
* 🎭 Supports customizable writing tones
* 🌡️ Adjustable Temperature for controlling creativity
* 🎯 Adjustable Top-P for controlling output diversity
* 🤖 Uses Google Gemini for content generation
* 🔄 Dynamically builds prompts based on user input
* 🔐 Uses environment variables to protect the API key

## 🛠️ Technologies Used

* Python
* Google Gemini API
* Google Gen AI SDK
* python-dotenv
* Prompt Engineering

## 📁 Project Structure

```text
Project2_Copywriter/
│
├── app.py
├── prompt.py
├── requirements.txt
├── README.md
├── .env
└── venv/
```

### `app.py`

Main Python application that:

* Collects user inputs
* Reads the Gemini API key
* Creates the Gemini client
* Sends the generated prompt to the model
* Applies Temperature and Top-P
* Displays the generated marketing copy

### `prompt.py`

Contains the dynamic prompt template used to construct the marketing instruction based on:

* Product
* Description
* Platform
* Tone

### `.env`

Stores the Gemini API key securely.

Example:

```text
GEMINI_API_KEY=your_api_key_here
```

**Do not upload your actual API key to GitHub.**

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Project2_Copywriter
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Key Configuration

Create a `.env` file in the root directory:

```text
GEMINI_API_KEY=your_actual_api_key
```

You can obtain a Gemini API key through Google AI Studio.

Never commit the `.env` file to GitHub.

Add this to `.gitignore`:

```text
.env
venv/
__pycache__/
```

## ▶️ Running the Application

Run:

```bash
python app.py
```

The application will ask for the following information:

```text
Product Name:
Product Description:
Platform (LinkedIn/Instagram/Email):
Tone:
Temperature (0-1):
Top-P (0-1):
```

## 💻 Example Input

```text
Product Name:
Smart Water Bottle

Product Description:
A smart water bottle that tracks your daily water intake
and reminds you to stay hydrated.

Platform:
Instagram

Tone:
Exciting

Temperature:
0.8

Top-P:
0.9
```

## 🤖 Example Output

```text
💧 Stay Hydrated Smarter!

Meet the Smart Water Bottle, your intelligent hydration companion.
Track your daily water intake, stay on top of your hydration goals,
and make every sip count.

✨ Smart tracking
💧 Hydration reminders
📊 Daily intake monitoring

Stay hydrated. Stay healthy. Get yours today!
```

*The actual output will vary depending on the model response and selected generation parameters.*

## 🎛️ Temperature

Temperature controls the creativity and randomness of the generated response.

Typical examples:

| Temperature | Behavior         |
| ----------- | ---------------- |
| 0.1         | More predictable |
| 0.5         | Balanced         |
| 0.9         | More creative    |

Higher values can produce more varied responses, while lower values generally produce more predictable responses.

## 🎯 Top-P

Top-P controls the range of possible tokens considered during generation.

Example values:

```text
0.2
0.5
0.9
```

Experimenting with different Top-P values can produce different levels of variation in the generated content.

## 🔄 Dynamic Prompt Generation

The application dynamically constructs the prompt using user-provided variables.

For example:

```text
Product Name → Smart Water Bottle
Platform → Instagram
Tone → Exciting
```

These values are inserted into the prompt template before it is sent to Gemini.

This allows the same application to generate different marketing content without manually rewriting the prompt.

## 📱 Supported Platforms

### LinkedIn

Designed for professional and business-oriented content.

### Instagram

Designed for engaging social media content, including emojis and calls-to-action.

### Email

Designed for more structured and formal marketing communication.

## 🧪 Testing

The project can be tested by changing:

* Product descriptions
* Platforms
* Tones
* Temperature
* Top-P

For example, generate the same product description for:

```text
LinkedIn + Professional
Instagram + Exciting
Email + Formal
```

Then compare how the generated content changes.

## 🎓 Learning Outcomes

Through this project, the following concepts are demonstrated:

* Dynamic prompt templates
* Prompt engineering
* User-defined variables
* Generative AI API integration
* Text generation
* Temperature tuning
* Top-P tuning
* Platform-specific content generation
* Environment variable management

## 📌 Project Requirements

This project fulfills the core requirements of the DecodeLabs Generative AI Project 2:

* Accept Product Name
* Accept Product Description
* Accept Platform
* Accept Tone
* Dynamically inject variables into a prompt template
* Generate marketing copy using a generative model
* Control Temperature
* Control Top-P

## 👨‍💻 Author

**Rahul Gupta**

B.Sc. (Hons) Computer Science
Delhi University

Generative AI Intern at DecodeLabs

## 📄 License

This project was created for educational and internship purposes.
