# def main():
#     print("Hello from fast-mcp-server!")


# if __name__ == "__main__":
#     main()
import random 
from fastmcp import FastMCP

# create a fastmcp server instance
mcp=FastMCP(name="Roll dice Server")

@mcp.tool
def roll_dice(n_dice:int=1) -> list[int]:
    """Roll n_dice 6-sides dice and return the results."""
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(first:float,second:float)->float:
    """Add two number and return result."""
    return first + second

if __name__=="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)