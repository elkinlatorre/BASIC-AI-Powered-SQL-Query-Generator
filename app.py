
import streamlit as st
from dotenv import load_dotenv
from db_service import init_db, execute_query
from llm_service import get_llm_response

# Load environment variables
load_dotenv()

# Initialize DB (safe to call multiple times as it checks for existence)
init_db()

# Streamlit App Configuration
st.set_page_config(page_title="SQL Query Generator | Demo", page_icon="🤖")

# Logo and Title
# Note: Using emoji if logo file is missing or just generic
try:
    st.image("logo123.png", width=200)
except Exception:
    st.write("🤖") # Fallback

st.title("AI-Powered SQL Assistant")
st.markdown("""
Ask any question about the student database, and I will generate the SQL query and fetch the results for you.
**Database Schema:** _Student Name, Class, Section, Marks_
""")

# User Input
question = st.text_input("Enter your question:", key="question", placeholder="e.g., How many students scored above 80?")

if st.button("Submit"):
    if not question:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating SQL query..."):
            # Get SQL from LLM
            sql_query = get_llm_response(question)
            
            if sql_query:
                st.success(f"Generated SQL: `{sql_query}`")
                
                # Execute SQL
                results = execute_query(sql_query)
                
                st.subheader("Query Results:")
                if results:
                    # formatting results niceley
                    for row in results:
                        st.write(row)
                else:
                    st.info("No records found or query returned no data.")
            else:
                st.error("Failed to generate a valid SQL query. Please try again.")