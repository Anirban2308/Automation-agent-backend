import os
import random
import sqlite3
import cohere
from dotenv import load_dotenv
from prompts import generate_prompt
from db import init_db

load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))

init_db()

platforms = ["LinkedIn", "Email", "Ad Copy"]

product = input("Enter product/service: ")
audience = input("Target audience: ")
tone = input("Tone (professional/friendly): ")

conn = sqlite3.connect("content.db")
cursor = conn.cursor()

for platform in platforms:
    prompt = generate_prompt(platform, product, audience, tone)

    response = co.chat(
       
        message=prompt,
        temperature=0.7
    )

    content = response.text.strip()
    print(f"\n--- {platform} Content ---")
    print(content)
    engagement_score = random.randint(50, 100)

    cursor.execute(
        "INSERT INTO content (platform, content, engagement_score) VALUES (?, ?, ?)",
        (platform, content, engagement_score)
    )

conn.commit()
conn.close()

print("✅ Content generated and stored successfully.")