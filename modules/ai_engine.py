import json
import re

from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL


class CodeAnalyzer:

    def __init__(self):

        if not GEMINI_API_KEY:

            raise ValueError(
                "Gemini API key is not configured."
            )

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        self.model = GEMINI_MODEL

    def build_prompt(self, code, language):

        prompt = f"""
You are an expert software engineer, programming
teacher and code reviewer.

Analyze the following {language} source code.

Return a comprehensive analysis in JSON format.

SOURCE CODE:

{code}

IMPORTANT INSTRUCTIONS:

1. Explain the code line by line.
2. Identify syntax errors.
3. Identify possible runtime errors.
4. Identify logical errors and potential bugs.
5. If the code is correct, explicitly mention that.
6. Provide corrected code.
7. Never silently change the intended program behavior.
8. Explain every correction.
9. Analyze time complexity using Big-O notation.
10. Analyze auxiliary space complexity.
11. Explain the reasoning behind complexity estimates.
12. Suggest meaningful code improvements.
13. Do not invent errors.
14. If complexity cannot be determined precisely,
    explain the assumptions.
15. Never execute the submitted source code.

Return ONLY valid JSON using this structure:

{{
    "summary": "Short description of the program",

    "explanation": [
        {{
            "line": 1,
            "code": "source line",
            "meaning": "Explanation"
        }}
    ],

    "errors": [
        {{
            "type": "Syntax/Runtime/Logical/Warning",
            "line": 1,
            "description": "Error description",
            "solution": "How to fix it"
        }}
    ],

    "corrected_code": "Complete corrected source code",

    "corrections": [
        {{
            "description": "What was changed",
            "reason": "Why it was changed"
        }}
    ],

    "complexity": {{
        "time": "O(n)",
        "time_explanation": "Reasoning",
        "space": "O(1)",
        "space_explanation": "Reasoning"
    }},

    "suggestions": [
        "Improvement suggestion 1",
        "Improvement suggestion 2"
    ]
}}

Ensure the JSON is valid.
Do not include Markdown code fences around the JSON.
"""

        return prompt

    def parse_response(self, response_text):

        response_text = response_text.strip()

        # Remove Markdown code fences if present

        response_text = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            response_text,
            flags=re.IGNORECASE
        )

        result = json.loads(response_text)

        required_keys = [
            "summary",
            "explanation",
            "errors",
            "corrected_code",
            "corrections",
            "complexity",
            "suggestions"
        ]

        for key in required_keys:

            if key not in result:

                raise ValueError(
                    f"AI response is missing: {key}"
                )

        if not isinstance(result["explanation"], list):
            raise ValueError("Invalid explanation format.")

        if not isinstance(result["errors"], list):
            raise ValueError("Invalid errors format.")

        if not isinstance(result["suggestions"], list):
            raise ValueError("Invalid suggestions format.")

        if not isinstance(result["complexity"], dict):
            raise ValueError("Invalid complexity format.")

        if not isinstance(result["corrected_code"], str):
            raise ValueError("Invalid corrected code format.")

        return result

    def analyze(self, code, language):

        if not code or not code.strip():

            raise ValueError(
                "Please provide source code for analysis."
            )

        prompt = self.build_prompt(
            code,
            language
        )

        response = self.client.models.generate_content(

            model=self.model,

            contents=prompt,

            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.2,
                max_output_tokens=8192
            )
        )

        if not response.text:

            raise ValueError(
                "Gemini returned an empty response."
            )

        return self.parse_response(response.text)