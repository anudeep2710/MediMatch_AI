"""
Setup script for MediMatch AI
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="medimatch-ai",
    version="1.0.0",
    author="Pavan Kontham",
    author_email="your.email@example.com",
    description="An AI-powered drug discovery platform for molecular analysis and visualization",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/pavankontham/MediMatch_AI",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Healthcare Industry",
        "Topic :: Scientific/Engineering :: Bio-Informatics",
        "Topic :: Scientific/Engineering :: Chemistry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "medimatch=app:main",
        ],
    },
    include_package_data=True,
    keywords="drug-discovery bioinformatics chemistry machine-learning ai pharmaceutical",
    project_urls={
        "Bug Reports": "https://github.com/pavankontham/MediMatch_AI/issues",
        "Source": "https://github.com/pavankontham/MediMatch_AI",
        "Documentation": "https://github.com/pavankontham/MediMatch_AI#readme",
    },
)

