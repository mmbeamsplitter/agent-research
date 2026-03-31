"""
Core data models for AgentResearch.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class ResearchDomain(Enum):
    """Supported research domains."""
    HEALTHCARE = "healthcare"
    FINANCE = "finance"
    EDUCATION = "education"
    GENERAL = "general"


class AgentRole(Enum):
    """Roles for specialized agents."""
    SEARCH = "search"
    RETRIEVE = "retrieve"
    SYNTHESIZE = "synthesize"
    VALIDATE = "validate"


@dataclass
class ResearchSource:
    """A single research source."""
    url: str
    title: str
    content: str
    relevance_score: float
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.utcnow)


@dataclass
class ResearchFinding:
    """A synthesized research finding."""
    claim: str
    evidence: List[str]
    confidence: float
    sources: List[ResearchSource]
    domain: ResearchDomain


@dataclass
class ResearchResult:
    """Complete research result."""
    query: str
    summary: str
    findings: List[ResearchFinding]
    sources: List[ResearchSource]
    domain: ResearchDomain
    confidence_score: float
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.utcnow)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "query": self.query,
            "summary": self.summary,
            "findings": [
                {
                    "claim": f.claim,
                    "evidence": f.evidence,
                    "confidence": f.confidence,
                    "domain": f.domain.value
                }
                for f in self.findings
            ],
            "sources": [
                {
                    "url": s.url,
                    "title": s.title,
                    "relevance_score": s.relevance_score
                }
                for s in self.sources
            ],
            "domain": self.domain.value,
            "confidence_score": self.confidence_score,
            "created_at": self.created_at.isoformat()
        }


@dataclass
class ResearchConfig:
    """Configuration for research orchestrator."""
    domain: ResearchDomain = ResearchDomain.GENERAL
    max_sources: int = 20
    research_depth: int = 3
    llm_model: str = "default"
    temperature: float = 0.7
    enable_validation: bool = True
    
    def __post_init__(self):
        """Validate configuration."""
        if self.max_sources < 1:
            raise ValueError("max_sources must be at least 1")
        if self.research_depth < 1:
            raise ValueError("research_depth must be at least 1")
        if not 0 <= self.temperature <= 1:
            raise ValueError("temperature must be between 0 and 1")


@dataclass
class AgentTask:
    """A task assigned to an agent."""
    agent_role: AgentRole
    query: str
    context: Optional[Dict[str, Any]] = None
    dependencies: List[str] = field(default_factory=list)
    result: Optional[Any] = None
    status: str = "pending"
    timestamp: datetime = field(default_factory=datetime.utcnow)