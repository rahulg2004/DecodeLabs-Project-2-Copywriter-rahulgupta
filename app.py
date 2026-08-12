import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompt import generate_prompt

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file.")

client = genai.Client(api_key=api_key)

model = "gemini-3.5-flash"

print("\n" + "=" * 70)
print("✨ AUTOMATED COPYWRITING & TONE TRANSFORMER ✨")
print("=" * 70)
print("🤖 Powered by Google Gemini")
print("📝 Generate platform-specific marketing content with AI")
print("=" * 70)

print("\n📋 ENTER PRODUCT DETAILS")
print("-" * 70)

product = input("🏷️  Product Name: ")
description = input("📄 Product Description: ")
platform = input("📱 Platform (LinkedIn/Instagram/Email): ")
tone = input("🎭 Tone: ")
temperature = float(input("🌡️  Temperature (0-1): "))
top_p = float(input("🎯 Top-P (0-1): "))

prompt = generate_prompt(
    product,
    description,
    platform,
    tone
)

print("\n" + "=" * 70)
print("🧠 GENERATED PROMPT")
print("=" * 70)

print(prompt)

print("\n" + "=" * 70)
print("⚡ GENERATING MARKETING COPY...")
print("=" * 70)

response = client.models.generate_content(
    model=model,
    contents=prompt,
    config=types.GenerateContentConfig(
        temperature=temperature,
        top_p=top_p
    )
)

print("\n" + "=" * 70)
print("✨ GENERATED MARKETING COPY ✨")
print("=" * 70)

print(response.text)

print("\n" + "=" * 70)
print("✅ Content generation completed successfully!")
print("🚀 Thank you for using the AI Copywriting Transformer.")
print("=" * 70)