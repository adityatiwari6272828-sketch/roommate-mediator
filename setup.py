"""Setup configuration for Roommate Conflict Mediator."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="roommate-mediator",
    version="1.0.0",
    author="Vectorize.io",
    description="AI-powered roommate conflict mediator using Hindsight memory system",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Home Automation",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.10",
    install_requires=[
        "python-dotenv>=1.0.0",
        "pydantic>=2.0.0",
        "requests>=2.31.0",
        "colorama>=0.4.6",
    ],
    extras_require={
        "hindsight": ["hindsight-sdk>=0.1.0"],  # For production with Hindsight Cloud
        "dev": ["pytest>=7.0.0", "flake8>=4.0.0", "mypy>=0.950"],
    },
    entry_points={
        "console_scripts": [
            "roommate-mediator=src.cli:main",
        ],
    },
)
