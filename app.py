import os
import sqlite3
from google import genai
from dotenv import load_dotenv

# 1. Load hidden system configurations
load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("❌ Critical Error: GEMINI_API_KEY is missing from your .env file!")

# 2. Initialize GenAI Client
client = genai.Client(api_key=api_key)

def ask_gemini_for_sql(user_query):
    """
    Sends the user query along with strict database schema parameters to Gemini.
    Enforces exact casing matching the raw CSV layout definition.
    """
    prompt = f"""
    You are an expert SQL engineer writing queries for a SQLite database.
    Given the database schema below, write a valid SQL query to answer the user's question.
    
    CRITICAL PROMPT RULES:
    1. Return ONLY the raw SQL code. No explanations, no markdown, no backticks.
    2. You must enclose columns containing spaces in double quotes (e.g., "SKU Code", "Design No.").
    3. You must ONLY use the exact columns listed below. Do not assume or invent names like 'product_name' or 'price'.
    
    Table Name: sales
    Exact Columns Available (Case-Sensitive): "SKU Code", "Design No.", "Stock", "Category", "Size", "Color"
    
    Mapping Specifications:
    - If user mentions "products", "items", or "sku", use `"SKU Code"` or `"Design No."`.
    - If user asks for "volume", "quantity", or "total sales", use `SUM("Stock")`.
    - If user asks for "remaining inventory", use `"Stock"`.
    
    User Question: {user_query}
    SQL Query:
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
    )
    
    cleaned_query = response.text.strip()
    if cleaned_query.startswith("```"):
        cleaned_query = cleaned_query.replace("```sql", "").replace("```", "").strip()
        
    return cleaned_query

def run_sql_query(sql_query):
    """Executes the AI-generated SQL query securely against the local SQLite instance."""
    conn = sqlite3.connect("enterprise.db")
    cursor = conn.cursor()
    try:
        cursor.execute(sql_query)
        results = cursor.fetchall()
        return results
    except Exception as e:
        return f"Database Execution Error: {e}"
    finally:
        conn.close()