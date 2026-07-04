import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from app.agents.state import AgentState
from app.core.config import settings

def generate_roadmap_node(state: AgentState):
    """
    Generates a personalized learning roadmap based on missing skills.
    """
    skill_gap = state.get("skill_gap", {})

    if not skill_gap:
        return {"current_step": "planner"}

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", api_key=settings.GEMINI_API_KEY)
    
    prompt = PromptTemplate(
        input_variables=["skill_gap"],
        template="""
        You are an expert Career Mentor.
        Create a practical 30-day learning roadmap to help the candidate acquire these missing skills and weak areas:
        
        {skill_gap}
        
        Return a JSON object strictly following this structure:
        {{
            "week_1": "Focus area and tasks",
            "week_2": "Focus area and tasks",
            "week_3": "Focus area and tasks",
            "week_4": "Focus area and tasks",
            "recommended_courses": ["Course 1", "Course 2"],
            "projects_to_build": ["Project 1"]
        }}
        Do not return markdown, only the raw JSON.
        """
    )
    
    try:
        chain = prompt | llm
        response = chain.invoke({"skill_gap": json.dumps(skill_gap)})
        
        raw_output = response.content.strip()
        if raw_output.startswith("```json"):
            raw_output = raw_output[7:-3]
            
        roadmap = json.loads(raw_output)
        return {"roadmap": roadmap, "current_step": "planner"}
    except Exception as e:
        return {"current_step": "planner", "errors": [f"Roadmap generation failed: {str(e)}"]}
