"""
Research Orchestrator - Coordinates agent workflows for automated research.
"""

import asyncio
from typing import List, Optional, Dict, Any
import logging
from datetime import datetime

from .models import (
    ResearchResult, ResearchConfig, ResearchDomain,
    ResearchSource, ResearchFinding, AgentTask, AgentRole
)
from .agents import SearchAgent, RetrieveAgent, SynthesizeAgent

logger = logging.getLogger(__name__)


class ResearchOrchestrator:
    """Main orchestrator for research workflows."""
    
    def __init__(self, config: Optional[ResearchConfig] = None, llm_client=None):
        """Initialize orchestrator."""
        self.config = config or ResearchConfig()
        self.llm_client = llm_client
        
        # Initialize agents
        self.search_agent = SearchAgent(llm_client, self.config.__dict__)
        self.retrieve_agent = RetrieveAgent(llm_client, self.config.__dict__)
        self.synthesize_agent = SynthesizeAgent(llm_client, self.config.__dict__)
        
        logger.info(f"ResearchOrchestrator initialized for domain: {self.config.domain}")
    
    async def research(self, query: str, depth: int = None) -> ResearchResult:
        """
        Perform complete research workflow.
        
        Args:
            query: Research query
            depth: Research depth (overrides config)
        
        Returns:
            ResearchResult with findings and sources
        """
        start_time = datetime.utcnow()
        depth = depth or self.config.research_depth
        
        logger.info(f"Starting research for query: {query} (depth: {depth})")
        
        try:
            # Stage 1: Search for sources
            search_task = AgentTask(
                agent_role=AgentRole.SEARCH,
                query=query,
                context={'domain': self.config.domain.value}
            )
            sources = await self.search_agent.execute(search_task)
            
            if not sources:
                logger.warning("No sources found")
                return self._empty_result(query)
            
            # Stage 2: Retrieve and process content
            retrieve_task = AgentTask(
                agent_role=AgentRole.RETRIEVE,
                query=query,
                context={'sources': sources}
            )
            processed_sources = await self.retrieve_agent.execute(retrieve_task)
            
            # Stage 3: Synthesize findings
            synthesize_task = AgentTask(
                agent_role=AgentRole.SYNTHESIZE,
                query=query,
                context={'sources': processed_sources}
            )
            synthesis_result = await self.synthesize_agent.execute(synthesize_task)
            
            # Build comprehensive result
            research_result = ResearchResult(
                query=query,
                summary=synthesis_result['summary'],
                findings=self._build_findings(synthesis_result['findings'], sources),
                sources=processed_sources[:self.config.max_sources],
                domain=self.config.domain,
                confidence_score=synthesis_result['confidence_score'],
                metadata={
                    'depth': depth,
                    'total_sources_found': len(sources),
                    'total_sources_processed': len(processed_sources),
                    'duration_seconds': (datetime.utcnow() - start_time).total_seconds()
                }
            )
            
            logger.info(f"Research completed in {research_result.metadata['duration_seconds']:.2f}s")
            logger.info(f"Confidence score: {research_result.confidence_score:.2f}")
            
            return research_result
            
        except Exception as e:
            logger.error(f"Research failed: {e}", exc_info=True)
            raise
    
    async def research_batch(self, queries: List[str], max_concurrent: int = 3) -> List[ResearchResult]:
        """
        Perform research on multiple queries in parallel.
        
        Args:
            queries: List of research queries
            max_concurrent: Maximum concurrent research tasks
        
        Returns:
            List of ResearchResult objects
        """
        logger.info(f"Starting batch research for {len(queries)} queries")
        
        # Create semaphore for concurrency control
        semaphore = asyncio.Semaphore(max_concurrent)
        
        async def research_with_semaphore(query: str) -> ResearchResult:
            async with semaphore:
                return await self.research(query)
        
        # Execute research tasks in parallel
        results = await asyncio.gather(*[
            research_with_semaphore(query) for query in queries
        ], return_exceptions=True)
        
        # Filter out exceptions
        successful_results = [r for r in results if isinstance(r, ResearchResult)]
        failed_count = len(results) - len(successful_results)
        
        logger.info(f"Batch research completed: {len(successful_results)}/{len(queries)} successful")
        if failed_count > 0:
            logger.warning(f"{failed_count} queries failed")
        
        return successful_results
    
    def _build_findings(self, findings_text: List[str], sources: List[ResearchSource]) -> List[ResearchFinding]:
        """Build ResearchFinding objects from text."""
        findings = []
        
        for i, text in enumerate(findings_text, 1):
            # Create research finding from synthesis result
            finding = ResearchFinding(
                claim=text,
                evidence=[],  # Would be populated from source extraction
                confidence=0.8,  # Default confidence
                sources=sources[:3],  # Top 3 sources
                domain=self.config.domain
            )
            findings.append(finding)
        
        return findings
    
    def _empty_result(self, query: str) -> ResearchResult:
        """Return empty result when no sources found."""
        return ResearchResult(
            query=query,
            summary=f"No sources found for query: {query}",
            findings=[],
            sources=[],
            domain=self.config.domain,
            confidence_score=0.0,
            metadata={'error': 'no_sources_found'}
        )
    
    @classmethod
    def for_healthcare(cls, llm_client=None):
        """Create orchestrator configured for healthcare research."""
        config = ResearchConfig(domain=ResearchDomain.HEALTHCARE)
        return cls(config, llm_client)
    
    @classmethod
    def for_finance(cls, llm_client=None):
        """Create orchestrator configured for finance research."""
        config = ResearchConfig(domain=ResearchDomain.FINANCE)
        return cls(config, llm_client)
    
    @classmethod
    def for_education(cls, llm_client=None):
        """Create orchestrator configured for education research."""
        config = ResearchConfig(domain=ResearchDomain.EDUCATION)
        return cls(config, llm_client)