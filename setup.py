from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="agent-research",
    version="0.1.0",
    author="mmbeamsplitter",
    author_email="mmbeamsplitter@github",
    description="AI Research Orchestration Platform - Autonomous agents for automated research",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mmbeamsplitter/agent-research",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=[
        "aiohttp>=3.9.0",
        "anthropic>=0.18.0",
        "openai>=1.12.0",
        "pydantic>=2.5.0",
        "httpx>=0.27.0",
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.23.0",
        ],
        "vector": [
            "faiss-cpu>=1.7.4",
            "sentence-transformers>=2.3.0",
            "chromadb>=0.4.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "agent-research=agentresearch.cli:main",
        ],
    },
)