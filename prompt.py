def generate_prompt(product, description, platform, tone):

    prompt = f"""
You are an expert marketing copywriter.

Product Name:
{product}

Product Description:
{description}

Platform:
{platform}

Tone:
{tone}

Create engaging marketing copy specifically optimized for the selected platform.

Platform Guidelines:

- LinkedIn: Professional, informative, and business-focused.
  Use emojis sparingly and only when they improve readability.

- Instagram: Engaging, energetic, and visually appealing.
  Use relevant emojis naturally throughout the content.

- Email: Professional, clear, and persuasive.
  Use emojis only when appropriate for the tone.

Requirements:

1. Match the requested tone.
2. Adapt the content to the selected platform.
3. Include an attractive opening/headline.
4. Highlight the product's key benefits.
5. Include a clear call-to-action.
6. Use emojis only when appropriate.
7. Do not overuse emojis.
8. Do not mention that you are an AI.
9. Return only the final marketing copy.
"""

    return prompt