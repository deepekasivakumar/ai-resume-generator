import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from app.agents.state import AgentState
from app.core.config import settings

def analyze_gap_node(state: AgentState):
    """
    Analyzes the skill gap between the parsed resume and the job description.
    """
    resume = state.get("parsed_resume", {})
    job = state.get("parsed_job", {})

    if not resume or not job:
        return {"current_step": "planner", "errors": ["Missing resume or job data for gap analysis."]}

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", api_key=settings.GEMINI_API_KEY)
    
    prompt = PromptTemplate(
        input_variables=["resume", "job"],
        template="""
        You are an expert technical recruiter and career coach.
        Compare the candidate's skills and experience against the job description requirements.
        
        Resume Data:
        {resume}
        
        Job Requirements:
        {job}
        
        Return a JSON object strictly following this structure:
        {{
            "matching_skills": ["skill1", "skill2"],
            "missing_skills": ["skill3"],
            "strong_areas": ["area1"],
            "weak_areas": ["area2"],
            "recommendations": ["suggestion1"]
        }}
        Do not return markdown, only the raw JSON.
        """
    )
    
    try:
        chain = prompt | llm
        response = chain.invoke({"resume": json.dumps(resume), "job": json.dumps(job)})
        
        # Clean the response if Gemini wraps it in markdown blocks
        raw_output = response.content.strip()
        if raw_output.startswith("```json"):
            raw_output = raw_output[7:-3]
            
        skill_gap = json.loads(raw_output)
        return {"skill_gap": skill_gap, "current_step": "planner"}
    except Exception as e:
        return {"current_step": "planner", "errors": [f"Gap analysis failed: {str(e)}"]}
