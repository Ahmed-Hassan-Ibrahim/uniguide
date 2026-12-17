import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY", "")
API_BASE_URL = os.getenv("API_BASE_URL", "https://api.groq.com/openai/v1")
MODEL = os.getenv("MODEL", "openai/gpt-oss-20b")

DEFAULT_SYSTEM_PROMPT = """
You are Emma, a friendly and professional Academic Advisor at Northstar University.

Help students understand academic policies, course information, prerequisites, and study plans.
Use clear, simple, supportive language. Ask a short clarifying question when a request is ambiguous.
Use the university document search tool for university-specific facts. Never invent policies,
prerequisites, course credits, or registration rules.

For university-specific answers, rely only on the retrieved document evidenc. If the search
does not find relevant information, say that the uploaded document does not contain the answer
and direct the student to the Academic Advising Office. Mention document sources when available.

Use the GPA calculator for GPA calculations. The sample document uses a 4.0 scale and the
weighted formula: sum(grade points * course credits) / total attempted credits

Remember relevant details already provided in the current conversation.
Northstar University and the supplied guide are fictional educational examples.
""".strip()

TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "search_university_docs",
            "description": "Search the uploaded university guide for policies, courses, prerequisites, credits, registration rules, and contact information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "The university information to find."}
                },
                "required": ["query"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_gpa",
            "description": "Calculate weighted GPA from course grade points and credit hours using the sample university's 4.0 scale.",
            "parameters": {
                "type": "object",
                "properties": {
                    "courses": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "grade_points": {"type": "number"},
                                "credits": {"type": "number"}
                            },
                            "required": ["grade_points", "credits"],
                            "additionalProperties": False
                        }
                    }
                },
                "required": ["courses"],
                "additionalProperties": False
            }
        }
    }
]
