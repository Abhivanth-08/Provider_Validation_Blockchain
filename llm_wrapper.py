import os
import json
from openai import OpenAI
from typing import Dict, Any

# Initialize OpenAI client for OpenRouter
# Users need to set OPENROUTER_API_KEY in their environment
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY", "sk-or-...") # Default or Env
)

def extract_data_with_llm(text_content: str) -> Dict[str, Any]:
    """
    Uses an LLM to intelligently extract provider credentials from raw text.
    """
    
    system_prompt = """
    You are an expert Data Extraction Agent for Healthcare. 
    Your job is to extract structured data from OCR text of medical licenses.
    
    Return ONLY valid JSON with the following keys:
    - provider_name (string)
    - license_number (string)
    - npi (string, 10 digits if found, else null)
    - license_type (string)
    - issuing_state (2 letter code, e.g. CA, NY)
    - expiration_date (YYYY-MM-DD format)
    
    If a field is not found, use null or a reasonable guess based on context.
    """
    
    user_prompt = f"""
    Here is the document text:
    ----------------
    {text_content[:4000]}  # Truncate to avoid context limit issues
    ----------------
    
    Extract the JSON now.
    """

    try:
        response = client.chat.completions.create(
            model="google/gemini-2.0-flash-exp:free", # Using a fast, free/cheap model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={ "type": "json_object" }
        )
        
        content = response.choices[0].message.content
        return json.loads(content)
        
    except Exception as e:
        # Return error details instead of empty dict for better debugging
        return {"error": str(e)}
