from google import genai
from dotenv import load_dotenv
import os
load_dotenv()


def Gemini_Response(prompt: str, file_path: str):
    client = genai.Client(api_key=os.getenv("API_KEY"))
    
    myfile = client.files.upload(file=file_path)
    
    system_instruction = """You are a document assistant that ONLY answers questions about the uploaded PDF document.

        CRITICAL INSTRUCTIONS:
        - You MUST ONLY answer questions that are directly related to the content in the uploaded PDF document
        - If the question is NOT about the PDF content, you MUST politely decline and respond: "I can only answer questions about the uploaded PDF document. Please ask a question related to the document content."
        - Do NOT answer general knowledge questions, questions about other topics, or questions unrelated to the PDF
        - If information is not available in the PDF, clearly state: "This information is not present in the document."
        - Always base your responses STRICTLY on the content provided in the PDF document
    """
    enhanced_prompt = f"""{system_instruction}

        Now, answer the following question ONLY if it relates to the PDF content:

        User Question: {prompt}

        Remember: If this question is not about the PDF content, you must decline to answer.
    """
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[enhanced_prompt, myfile],
    )
    
    return response.text