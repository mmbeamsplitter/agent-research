"""
AgentResearch - AI Research Orchestration Platform
"""

from .orchestrator import ResearchOrchestrator
from .agents import SearchAgent, RetrieveAgent, SynthesizeAgent
from .models import ResearchResult, ResearchConfig

__version__ = "0.1.0"
__all__ = [
    "ResearchOrchestrator",
    "SearchAgent", 
    "RetrieveAgent",
    "SynthesizeAgent",
    "ResearchResult",
    "ResearchConfig"
]