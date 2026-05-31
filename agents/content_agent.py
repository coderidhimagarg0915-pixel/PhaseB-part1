from google import genai
from dotenv import load_dotenv
import os

# ==========================
# LOAD ENV
# ==========================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# ==========================
# CONTENT AGENT
# ==========================

def content_agent(rag_output):

    prompt = f"""
You are a professional technical writer.

Convert the following information into a
well-structured business report.

Information:
{rag_output}

Include:
1. Title
2. Executive Summary
3. Key Findings
4. Conclusion

Make it professional.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# ==========================
# TESTING
# ==========================

if __name__ == "__main__":

    sample_data = """
Q3 Revenue: $2.4 Million
Net Profit: $0.9 Million
35 new enterprise customers were onboarded.
"""

    result = content_agent(sample_data)

    print(result)