from setuptools import setup

setup(
    name="cwl",
    version="1.0.0",
    description="Command Line Web Launcher for Linux",
    author="Momin Jan",

    py_modules=[
        "main",
        "arg"
    ],

    entry_points={
        "console_scripts": ["cwl=arg:main"]
    },
    python_requires=">=3.8",
    install_requires=[]
)