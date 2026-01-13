
import os
from typing import Optional
from groq import Groq

# Default system prompt
SYSTEM_PROMPT = """
You are an expert AI assistant specializing in converting natural language questions into SQL queries.

The SQL database is named STUDENT and contains the following columns:
- NAME (VARCHAR): Student name
- CLASS (VARCHAR): Class subject (e.g., 'Gen ai', 'excel')
- SECTION (VARCHAR): Class section (e.g., 'A', 'B')
- MARKS (INT): Score obtained

Follow these guidelines when generating SQL queries:
1. Ensure the output contains only the SQL query—do not include explanations, formatting marks (like ```sql), or extra text.
2. The query MUST start with SELECT.
3. Use proper SQL syntax for SQLite.
4. If the query involves filtering, apply appropriate WHERE clauses.
5. If an aggregation is required, use functions like COUNT(), AVG(), etc.

Examples:
Question: "How many student records are present?"
SQL Query: SELECT COUNT(*) FROM STUDENT;

Question: "List all students in the Gen ai class."
SQL Query: SELECT * FROM STUDENT WHERE CLASS = "Gen ai";
"""

def get_llm_response(question: str, model: str = "llama-3.3-70b-versatile") -> Optional[str]:
    """
    Sends the user question to the LLM and retrieves the generated SQL query.
    
    Args:
        question: The natural language question from the user.
        model: The Groq model to use.
        
    Returns:
        The generated SQL query string, or None if an error occurs.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY environment variable not set.")
        return None
        
    client = Groq(api_key=api_key)
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": question}
            ],
            temperature=0.7,
            max_tokens=200
        )
        content = response.choices[0].message.content
        if content:
            # Clean up potential markdown formatting if the model disregards instructions
            cleaned_content = content.replace("```sql", "").replace("```", "").strip()
            return cleaned_content
        return None
        
    except Exception as e:
        print(f"Error calling LLM: {e}")
        return None
