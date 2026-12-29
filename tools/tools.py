import subprocess
from fastmcp import FastMCP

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
    
if __name__ == "__main__":
    mcp.run()