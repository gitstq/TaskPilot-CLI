#!/usr/bin/env python3
"""
TaskPilot - Setup Script
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="taskpilot-cli",
    version="1.0.0",
    author="TaskPilot Team",
    author_email="taskpilot@example.com",
    description="Intelligent AI Task Decomposition & Execution Engine CLI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/taskpilot",
    py_modules=["taskpilot"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Productivity :: Task Management",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "taskpilot=taskpilot:main",
            "tp=taskpilot:main",
        ],
    },
    keywords="task management, productivity, cli, ai, decomposition, project management",
    project_urls={
        "Bug Reports": "https://github.com/gitstq/taskpilot/issues",
        "Source": "https://github.com/gitstq/taskpilot",
        "Documentation": "https://github.com/gitstq/taskpilot#readme",
    },
)
