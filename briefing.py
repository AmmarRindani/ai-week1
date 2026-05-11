import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

headlines = [
    "RBI holds repo rate at 6.5% amid inflation concerns",
    "Tata Motors reports record EV sales in Q1 FY26",
    "India signs semiconductor deal with Japan and South Korea",
    "Startup funding in India drops 18% year-on-year",
    "Google opens largest AI research lab in Bengaluru",
]
def format_headlines(headlines):
    return "\n".join([f"- {h}" for h in headlines])

def generate_briefing(headlines, tone):
    tone_descriptions = {
        "founder": "a busy founder who wants sharp, actionable insights",
        "student": "a business student who needs simple explanations of what each headline means",
        "investor": "an investor focused on risk, opportunity, and where money might move",
    }

    audience = tone_descriptions[tone]

    prompt = f"""You are a sharp business analyst writing a morning briefing for {audience}.

Here are today's headlines:
{format_headlines(headlines)}

Write a morning briefing with:
1. A one sentence overall market mood
2. Three key takeaways, each max 2 sentences
3. One thing to watch today

Be direct. No filler. Use plain language."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

briefing = generate_briefing(headlines, "student")
print("=== YOUR MORNING BRIEFING ===\n")
print(briefing)
