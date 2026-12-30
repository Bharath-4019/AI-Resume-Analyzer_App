import os
import time

from dotenv import load_dotenv
from google import genai


load_dotenv()


client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_resume(resume_text, target_role):

    prompt = f"""

You are an expert technical recruiter and ATS resume evaluator.

Analyze the resume based on the target job role.

TARGET JOB ROLE:

{target_role}


Evaluate:

1. Candidate profile
2. Technical skills
3. Education
4. Projects
5. Experience
6. Match percentage for this role
7. Missing skills required for this role
8. Resume improvement suggestions
9. Suitable related roles


Important rules:

- Missing skills must be based ONLY on the target role.
- Recommended roles must be related to the target role.
- Do not suggest unrelated jobs.
- Focus on technical/software career paths.
- Return only valid JSON.
- Do not add markdown or explanations.


JSON FORMAT:

{{
"name":"",
"email":"",
"phone":"",

"target_role":"",

"match_percentage":"",

"skills":[],

"education":"",

"experience":"",

"projects":[],

"summary":"",

"missing_skills":[],

"recommended_roles":[],

"improvement_suggestions":[]
}}


RESUME:

{resume_text}

"""


    models = [
    "gemini-3.8-flash"
    ]

    for model in models:

        try:

            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            return response.text


        except Exception as e:

            error_message = str(e)


            if "503" in error_message:

                time.sleep(5)
                continue

            else:

                return f"ERROR: {error_message}"


    return "AI service unavailable. Please try again later."