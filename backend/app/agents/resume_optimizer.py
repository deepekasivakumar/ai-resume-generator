import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from app.agents.state import AgentState
from app.core.config import settings

def optimize_resume_node(state: AgentState):
    """
    Rewrites and optimizes the resume text to be more ATS-friendly and tailored to the job.
    """
    resume_text = state.get("resume_text", "")
    skill_gap = state.get("skill_gap", {})

    if not resume_text:
        return {"current_step": "planner"}

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", api_key=settings.GEMINI_API_KEY)
    
    prompt = PromptTemplate(
        input_variables=["resume_text", "skill_gap"],
        template="""
        You are a professional ATS Resume Writer.
        Rewrite the following resume to highlight the matching skills and subtly bridge the missing skills where applicable.
        Make the bullet points action-oriented (using the STAR method).
        
        Skill Gap Analysis context:
        {skill_gap}
        
        Original Resume:
        {resume_text}
        
        Provide the rewritten, optimized resume text in a clear markdown structure.
        """
    )
    
    try:
        chain = prompt | llm
        response = chain.invoke({"resume_text": resume_text, "skill_gap": json.dumps(skill_gap)})
        
        return {"optimized_resume": response.content, "current_step": "planner"}
    except Exception as e:
        return {"current_step": "planner", "errors": [f"Resume optimization failed: {str(e)}"]}
