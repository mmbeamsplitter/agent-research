"""
Usage examples for AgentResearch.
"""

import asyncio
from agentresearch import ResearchOrchestrator, ResearchConfig, ResearchDomain


async def example_basic_research():
    """Basic research example."""
    # Initialize orchestrator
    orchestrator = ResearchOrchestrator()
    
    # Perform research
    result = await orchestrator.research(
        query="machine learning in healthcare",
        depth=2
    )
    
    # Print results
    print(f"Query: {result.query}")
    print(f"\nSummary:\n{result.summary}")
    print(f"\nSources: {len(result.sources)}")
    for source in result.sources[:3]:
        print(f"  - {source.title} (relevance: {source.relevance_score:.2f})")
    
    print(f"\nConfidence Score: {result.confidence_score:.2f}")


async def example_healthcare_research():
    """Healthcare-specific research example."""
    # Initialize healthcare-focused orchestrator
    orchestrator = ResearchOrchestrator.for_healthcare()
    
    # Perform research
    result = await orchestrator.research(
        query="CAR-T cell therapy clinical trials",
        depth=3
    )
    
    print("=== Healthcare Research Results ===")
    print(f"Query: {result.query}")
    print(f"\n{result.summary}")
    
    print(f"\nKey Findings:")
    for finding in result.findings:
        print(f"  - {finding.claim}")
    
    print(f"\nTop Sources:")
    for source in result.sources[:5]:
        print(f"  [{source.relevance_score:.2f}] {source.title}")


async def example_finance_research():
    """Finance-specific research example."""
    orchestrator = ResearchOrchestrator.for_finance()
    
    result = await orchestrator.research(
        query="ESG investing trends 2026",
        depth=2
    )
    
    print("=== Finance Research Results ===")
    print(f"Query: {result.query}")
    print(f"\n{result.summary}")
    print(f"\nSources Analyzed: {len(result.sources)}")
    print(f"Confidence Score: {result.confidence_score:.2f}")


async def example_education_research():
    """Education-specific research example."""
    orchestrator = ResearchOrchestrator.for_education()
    
    result = await orchestrator.research(
        query="AI-powered personalized learning effectiveness",
        depth=2
    )
    
    print("=== Education Research Results ===")
    print(f"Query: {result.query}")
    print(f"\n{result.summary}")


async def example_batch_research():
    """Batch research example - multiple queries in parallel."""
    orchestrator = ResearchOrchestrator()
    
    queries = [
        "transformer architecture improvements",
        "renewable energy storage solutions",
        "quantum computing applications"
    ]
    
    print(f"Researching {len(queries)} queries in parallel...\n")
    
    results = await orchestrator.research_batch(queries, max_concurrent=3)
    
    for i, result in enumerate(results, 1):
        print(f"{i}. {result.query}")
        print(f"   Sources: {len(result.sources)} | Confidence: {result.confidence_score:.2f}")
        print()


async def example_custom_config():
    """Example with custom configuration."""
    custom_config = ResearchConfig(
        domain=ResearchDomain.GENERAL,
        max_sources=15,
        research_depth=4,
        temperature=0.5,
        enable_validation=True
    )
    
    orchestrator = ResearchOrchestrator(config=custom_config)
    
    result = await orchestrator.research(
        query="autonomous vehicles safety",
        depth=4
    )
    
    print("=== Custom Config Research ===")
    print(f"Config: max_sources={custom_config.max_sources}, depth={custom_config.research_depth}")
    print(f"\nResult: {result.summary[:200]}...")


def run_example(example_func):
    """Helper to run an example."""
    print(f"\n{'='*60}")
    print(f"Running: {example_func.__name__}")
    print('='*60)
    asyncio.run(example_func())


if __name__ == "__main__":
    # Run examples
    run_example(example_basic_research)
    run_example(example_healthcare_research)
    run_example(example_finance_research)
    run_example(example_education_research)
    run_example(example_batch_research)
    run_example(example_custom_config)