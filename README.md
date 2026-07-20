# AI Course Recommendation Agent

## Project Overview

This project is an AI-powered Course Recommendation Agent that suggests a personalized learning path based on a student's background, current skills, and career goals.

The recommendations are generated using the Groq API and the Llama 3.3 70B Versatile model while considering the available course catalog.

---

## Features

- Personalized course recommendations
- Uses Groq LLM (Llama 3.3 70B Versatile)
- Reads student profiles from a JSON file
- Reads available courses from a JSON file
- Generates an ordered learning path
- Explains why each course is recommended

---

## Project Structure

```
course-recommendation-agent/
│
├── app.py
├── llm.py
├── recommender.py
├── course_catalog.json
├── student_profiles.json
├── requirements.txt
├── README.md
├── outputs/
└── .gitignore
```

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
.\venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

Example:

```text
GROQ_API_KEY=your_groq_api_key
```

---

## Run the Project

```bash
python app.py
```

---

## Technologies Used

- Python
- Groq API
- Llama 3.3 70B Versatile
- python-dotenv
- JSON

---
## Sample Output
AI Course Recommendation Agent


Student: Rahul
Goal: AI Engineer

Recommended Learning Path:

1. Object-Oriented Programming
2. Data Structures and Algorithms
3. Machine Learning Basics
4. Deep Learning
5. Generative AI


## Author

Rohini Bheemanapalli

---

## Tradeoffs

- Uses a static JSON course catalog for simplicity.
- Recommendations are generated using the Groq LLM instead of a trained recommendation model.
- The project is designed as a CLI application to keep setup simple.
- With more time, I would add a web interface, database support, and semantic search.

---

## Future Improvements

- Streamlit web interface
- Database integration
- User authentication
- Dynamic course catalog
- Export recommendations to PDF

---

## Output Screenshot

![Output](images/output.png)