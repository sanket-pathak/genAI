from setuptools import setup, find_packages

setup(
    name='genAI',  
    version='0.1',
    author='Sanket Pathak',
    install_requires=[
        'openai',
        'langchain',
        'streamlit',   
        'python-dotenv',
        'PyPDF2'

    ],
    packages=find_packages()
)