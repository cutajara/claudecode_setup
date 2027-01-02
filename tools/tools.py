import subprocess
from fastmcp import FastMCP
import outlook_drafts

mcp = FastMCP("cutajara tool kit")

@mcp.tool()
def query_package_documentation(run_directory: str, inspect_function: str,
                                module_input: str, function_input = None) ->str:
    """
    Query the documentation of a module for clear understanding of the version the user has installed.
    
    run_directory (str): the path to the python environment (executable) for the project in use (eg ./.venv/Scripts/python)
    insepct_function (str): the query to make on the model, there are 4 options: getdoc, signature, getsource, getfile
            getdoc - Returns the docstring of the module / function
            signature - Returns the inputs to the function
            getsource - Returns the full source code of the module / function
            getfile - Returns the path to the module / function
            
    module_input (str): the module to import to query the documentation (eg: 'pandas')
    function_input (str): optional to enter the funciton to query (eg: 'DataFrame')

    Example Usage: query_package_documentation('./.venv/Scripts/python', 'getdoc', 'pandas', 'DataFrame')
    
    Returns:
        str: The documention queried or the error message returned
    
    """

    try:
        if function_input == None and inspect_function == 'signature':
            return "Error, can only all signature on a function, not a module"

        script = f"""import importlib
import inspect
import sys
module = importlib.import_module(sys.argv[1])
obj = getattr(module, sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else module
print(inspect.{inspect_function}(obj) or "No docstring found.")"""

        if function_input:
            result = subprocess.run(
                [run_directory, "-c", script, module_input, function_input],
                capture_output=True,
                text=True,
            )
        else:
            result = subprocess.run(
                [run_directory, "-c", script, module_input],
                capture_output=True,
                text=True,
            )
        if result.returncode ==1:
            return result.stderr
        else:

            return result.stdout
    except Exception as e:
        return f"Error processing query: {e}"
    
    
@mcp.tool()
def list_drafts_in_outlook() -> dict:
    """
    Lists all the drafts in the mailbox
    For each draft the recipients, CC, and subject are returned.
    The key, is the number of the draft (messsage_number), that can be used with _____ to view and edit the draft
    
    For example:
    
    list_drafts_in_outlook() returns:
    {0: {'To': 'Jane Doe',
         'CC': 'John Dow',
         'Subject': 'Foo Bar'
         }
    }
    
    get_draft(0) -> will return the text typed by the user
    
    update_draft(0, "Hello Jane, Foo Bar") -> will update the draft text
    
    Returns:
        dict:
    """
    return outlook_drafts.list_drafts_in_outlook()

@mcp.tool()
def get_draft(message_number: int) -> str:
    """
    Gets the draft text for requests draft message number from list_drafts_in_outlook

    Args:
        message_number (int): draft message number from list_drafts_in_outlook

    Returns:
        str: the draft text
    """
    return outlook_drafts.get_draft(message_number)
    
@mcp.tool()
def update_draft(message_number: int, new_text: str):
    """
    Replaces the draft text (from get_draft()) for the message_number from list_drafts_in_outlook()

    Args:
        message_number (int): the message_number from list_drafts_in_outlook()
        new_text (str): new text to replace the draft text from get_draft()

    """
    outlook_drafts.update_draft(message_number, new_text)


if __name__ == "__main__":
    mcp.run()