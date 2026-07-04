from typing import TypedDict, Optional, List, Dict, Any

class AgentState(TypedDict):
    resume_text: Optional[str]
    job_description: Optional[str]
    parsed_resume: Optional[Dict[str, Any]]
    parsed_job: Optional[Dict[str, Any]]
    skill_gap: Optional[Dict[str, Any]]
    ats_score: Optional[float]
    optimized_resume: Optional[str]
    interview_questions: Optional[List[str]]
    roadmap: Optional[Dict[str, Any]]
    current_step: str
    errors: List[str]
