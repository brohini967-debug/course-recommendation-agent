import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API key from .env
api_key = os.getenv("GROQ_API_KEY")


# Create Groq client
client = Groq(api_key=api_key)


def get_course_recommendation(student_profile, course_catalog):
    prompt = f"""
You are an AI Career Advisor.

Student Profile:
{student_profile}

Course Catalog:
{course_catalog}

Your task:
1. Recommend an ordered learning path.
2. Use ONLY the courses from the course catalog.
3. Respect prerequisites.
4. Explain why each course is recommended.
5. Do not invent new courses.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert AI Career Advisor."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    return response.choices[0].message.content