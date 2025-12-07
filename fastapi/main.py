from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

@Tool
def read_note(filepath: str) -> str:
    """Read the contents of a text file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        return f"Contents of '{filepath}':\n{content}"
    except FileNotFoundError:
        return f"Contents of '{filepath}' not found."
    except Exception as e:
        return f"Error while reading file: '{str(e)}"
    
    
@Tool
def write_note(filepath: str, content: str) -> str:
    """Write content to a text file. This will overwrite the file if it exists."""
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(content)
        return f"Successfully wrote {len(content)} charaters to '{filepath}'."
    except  Exception as e:
        return f"Error while writing to file: {str(e)}"