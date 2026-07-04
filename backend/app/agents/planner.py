# pyrefly: ignore [missing-import]
from langgraph.graph import StateGraph, END
from app.agents.state import AgentState

def planner_node(state: AgentState):
    """
    Decides the next node to route to.
    """
    if not state.get("parsed_resume"):
        return {"current_step": "parse_resume"}
    if state.get("job_description") and not state.get("parsed_job"):
        return {"current_step": "parse_job"}
    if state.get("parsed_resume") and state.get("parsed_job") and not state.get("skill_gap"):
        return {"current_step": "analyze_gap"}
    if state.get("skill_gap") and not state.get("ats_score"):
        return {"current_step": "analyze_ats"}
    if state.get("ats_score", 100) < 70 and not state.get("optimized_resume"):
        return {"current_step": "optimize_resume"}
    if not state.get("interview_questions"):
        return {"current_step": "generate_interview"}
    if not state.get("roadmap"):
        return {"current_step": "generate_roadmap"}
    
    return {"current_step": "end"}

from app.agents.skill_gap import analyze_gap_node
from app.agents.resume_optimizer import optimize_resume_node
from app.agents.interview_prep import generate_interview_node
from app.agents.roadmap import generate_roadmap_node

# Placeholder functions for parsing (since they don't strictly need LLMs, but they can use them)
def parse_resume_node(state: AgentState):
    return {"current_step": "planner"} # Actually done in API route

def parse_job_node(state: AgentState):
    return {"current_step": "planner"}

def analyze_ats_node(state: AgentState):
    return {"ats_score": 60, "current_step": "planner"}

def build_workflow():
    workflow = StateGraph(AgentState)
    
    workflow.add_node("planner", planner_node)
    workflow.add_node("parse_resume", parse_resume_node)
    workflow.add_node("parse_job", parse_job_node)
    workflow.add_node("analyze_gap", analyze_gap_node)
    workflow.add_node("analyze_ats", analyze_ats_node)
    workflow.add_node("optimize_resume", optimize_resume_node)
    workflow.add_node("generate_interview", generate_interview_node)
    workflow.add_node("generate_roadmap", generate_roadmap_node)

    # Routing logic
    def router(state: AgentState):
        step = state.get("current_step")
        if step == "end":
            return END
        return step

    workflow.set_entry_point("planner")
    workflow.add_conditional_edges("planner", router)

    # Edge from each node back to planner
    nodes = [
        "parse_resume", "parse_job", "analyze_gap", "analyze_ats",
        "optimize_resume", "generate_interview", "generate_roadmap"
    ]
    for node in nodes:
        workflow.add_edge(node, "planner")

    return workflow.compile()

career_agent = build_workflow()
