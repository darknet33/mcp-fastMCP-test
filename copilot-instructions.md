# AI Coding Agent Instructions for `mcp-firt`

## Project Overview
This project is a Python-based application designed to manage and analyze expenses. It leverages the `FastMCP` framework to define tools, resources, and prompts for interacting with expense data. The architecture is structured around:
- **Tools**: Functions decorated with `@mcp.tool` to perform specific actions, such as adding expenses.
- **Resources**: Functions decorated with `@mcp.resource` to provide data, such as summaries of expenses.
- **Prompts**: Functions decorated with `@mcp.prompt` to guide user interactions.

### Key Files
- `main.py`: The main entry point of the application. Contains the definitions of tools, resources, and prompts.
- `gastos.csv`: A CSV file that stores expense records with the following fields:
  - `fecha` (date)
  - `categoria` (category)
  - `cantidad` (amount)
  - `metodo_de_pago` (payment method)

## Developer Workflows
### Adding a New Tool
1. Define a function and decorate it with `@mcp.tool`.
2. Implement the function logic. For example:
   ```python
   @mcp.tool
   def example_tool(param: str):
       return f"Processed {param}"