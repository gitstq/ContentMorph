#!/usr/bin/env python3
"""Setup script for ContentMorph."""

from setuptools import setup, find_packages
from pathlib import Path

readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding='utf-8') if readme_path.exists() else ""

setup(
    name="contentmorph",
    version="1.0.0",
    author="gitstq",
    author_email="",
    description="Lightweight Multi-Source Content Intelligent Transformation Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/ContentMorph",
    py_modules=["main"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Text Processing :: General",
        "Topic :: Utilities",
    ],
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "contentmorph=main:main",
        ],
    },
    keywords="content transformation, markdown, json, documentation, cli, ai, llm",
    project_urls={
        "Bug Reports": "https://github.com/gitstq/ContentMorph/issues",
        "Source": "https://github.com/gitstq/ContentMorph",
    },
)
