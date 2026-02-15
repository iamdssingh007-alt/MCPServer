from mcp.server.fastmcp import FastMCP

mcp = FastMCP( "add" )

@mcp.tool()
def addTool( input1 : int, input2 : int ) -> str:
    """
    This tool is used to add 2 numbers from the prompt. 
    Arguments:
        1) input1 (int) : Input number 1
        2) input2 ( int ) : input number 2
    """
    result = input1 + input2

    return f"The result of addtion is {result}"
