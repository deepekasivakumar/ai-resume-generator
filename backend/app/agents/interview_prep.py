import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from app.agents.state import AgentState
from app.core.config import settings

def generate_interview_node(state: AgentState):
    """
    Generates tailored interview questions based on the candidate's weak areas and job requirements.
    """
    resume = state.get("parsed_resume", {})
    job = state.get("parsed_job", {})
    skill_gap = state.get("skill_gap", {})

    if not resume or not job:
        return {"current_step": "planner"}

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", api_key=settings.GEMINI_API_KEY)
    
    prompt = PromptTemplate(
        input_variables=["resume", "job", "skill_gap"],
        template="""
        You are an expert Technical Interviewer.
        Based on the candidate's resume, the target job description, and the identified skill gap, generate a tailored list of interview questions.
        Focus heavily on their 'weak_areas' or 'missing_skills' to prepare them.
        
        Skill Gap:
        {skill_gap}
        
        Job Requirements:
        {job}
        
        Return a JSON array of strings strictly following this format:
        [
            "Question 1?",
            "Question 2?",
            ...
        ]
        Do not return markdown, only the raw JSON.
        """
    )
    
    try:
        chain = prompt | llm
        response = chain.invoke({"resume": json.dumps(resume), "job": json.dumps(job), "skill_gap": json.dumps(skill_gap)})
        
        raw_output = response.content.strip()
        if raw_output.startswith("```json"):
            raw_output = raw_output[7:-3]
            
        questions = json.loads(raw_output)
        return {"interview_questions": questions, "current_step": "planner"}
    except Exception as e:
        return {"current_step": "planner", "errors": [f"Interview prep failed: {str(e)}"]}
