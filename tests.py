"""
Basic tests for AgentResearch.
"""

import pytest
import asyncio
from agentresearch import ResearchOrchestrator, ResearchConfig, ResearchDomain
from agentresearch.models import ResearchSource, ResearchResult


@pytest.mark.asyncio
async def test_basic_research():
    """Test basic research workflow."""
    orchestrator = ResearchOrchestrator()
    
    result = await orchestrator.research(
        query="test query",
        depth=1
    )
    
    assert isinstance(result, ResearchResult)
    assert result.query == "test query"
    assert isinstance(result.sources, list)
    assert result.confidence_score >= 0.0
    assert result.confidence_score <= 1.0


@pytest.mark.asyncio
async def test_healthcare_research():
    """Test healthcare research workflow."""
    orchestrator = ResearchOrchestrator.for_healthcare()
    
    result = await orchestrator.research(
        query="medical test query",
        depth=1
    )
    
    assert result.domain == ResearchDomain.HEALTHCARE
    assert isinstance(result.summary, str)


@pytest.mark.asyncio
async def test_finance_research():
    """Test finance research workflow."""
    orchestrator = ResearchOrchestrator.for_finance()
    
    result = await orchestrator.research(
        query="finance test query",
        depth=1
    )
    
    assert result.domain == ResearchDomain.FINANCE


@pytest.mark.asyncio
async def test_education_research():
    """Test education research workflow."""
    orchestrator = ResearchOrchestrator.for_education()
    
    result = await orchestrator.research(
        query="education test query",
        depth=1
    )
    
    assert result.domain == ResearchDomain.EDUCATION


@pytest.mark.asyncio
async def test_batch_research():
    """Test batch research workflow."""
    orchestrator = ResearchOrchestrator()
    
    queries = ["query1", "query2"]
    results = await orchestrator.research_batch(queries, max_concurrent=2)
    
    assert len(results) == 2
    assert all(isinstance(r, ResearchResult) for r in results)


def test_research_config_validation():
    """Test research configuration validation."""
    config = ResearchConfig(
        domain=ResearchDomain.HEALTHCARE,
        max_sources=10,
        research_depth=2,
        temperature=0.7
    )
    
    assert config.domain == ResearchDomain.HEALTHCARE
    assert config.max_sources == 10
    assert config.research_depth == 2
    assert config.temperature == 0.7


def test_invalid_config_raises_error():
    """Test that invalid config raises errors."""
    with pytest.raises(ValueError):
        ResearchConfig(max_sources=0)  # Invalid: must be >= 1
    
    with pytest.raises(ValueError):
        ResearchConfig(research_depth=0)  # Invalid: must be >= 1
    
    with pytest.raises(ValueError):
        ResearchConfig(temperature=1.5)  # Invalid: must be between 0 and 1


def test_research_result_to_dict():
    """Test ResearchResult serialization."""
    from datetime import datetime
    
    result = ResearchResult(
        query="test query",
        summary="test summary",
        findings=[],
        sources=[],
        domain=ResearchDomain.GENERAL,
        confidence_score=0.85,
        metadata={},
        created_at=datetime.utcnow()
    )
    
    result_dict = result.to_dict()
    
    assert result_dict["query"] == "test query"
    assert result_dict["summary"] == "test summary"
    assert result_dict["confidence_score"] == 0.85
    assert result_dict["domain"] == "general"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])