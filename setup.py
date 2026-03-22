from setuptools import setup, find_packages

setup(
    name="tool-selector",
    version="0.1.0",
    description="Tool-Selection Assistant - Helps agents pick the best-fit tool for a given task",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'tool-selector=tool_selector.main:main',
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)