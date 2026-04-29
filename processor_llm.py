from dotenv import load_dotenv
from openai import OpenAI, RateLimitError, APIError
import os
import re

# Load environment variables from .env
load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables")

# Initialize OpenAI client
client = OpenAI(
    api_key=api_key,
    timeout=15
)

def classify_with_llm(log_msg: str) -> str:
    """
    Classify a log message using OpenAI into:
    - Workflow Error
    - Deprecation Warning
    - Unclassified
    """

    prompt = f"""
    Classify the log message into:

    Workflow Error
    Deprecation Warning
    Unclassified

    Return ONLY:
    <category>label</category>

    Log:
    {log_msg}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        content = response.choices[0].message.content or ""

        match = re.search(
            r"<category>\s*(.*?)\s*</category>",
            content,
            re.DOTALL
        )

        return match.group(1).strip() if match else "Unclassified"

    except RateLimitError:
        # Quota exceeded or billing issue
        return "Unclassified"

    except APIError:
        # Any OpenAI-side error
        return "Unclassified"

    except Exception:
        # Absolute safety net
        return "Unclassified"


# -----------------------------
# Local testing
# -----------------------------
if __name__ == "__main__":
    print(classify_with_llm(
        "Case escalation for ticket ID 7324 failed because the assigned support agent is no longer active."
    ))

    print(classify_with_llm(
        "The 'ReportGenerator' module will be retired in version 4.0. Please migrate to the 'AdvancedAnalyticsSuite' by Dec 2025"
    ))

    print(classify_with_llm(
        "System reboot initiated by user 12345."
    ))
