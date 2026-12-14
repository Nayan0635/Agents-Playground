from mcp.server import MCPServer
mcp = MCPServer("math-server")

@mcp.tool()
def addition(a:int , b: int) -> int:
    '''Add two numbers'''
    return a + b

@mcp.tool()
def multiply(a:int , b: int) -> int:
    '''multiply two numbers'''
    return a * b

if __name__ == '__main__':
    mcp.run()