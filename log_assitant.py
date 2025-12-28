from smolagents  import Tool, CodeAgent,InferenceClientModel
from log_reader_tool import GetLogsByDateTool

log_tool = GetLogsByDateTool(log_folder="./logs")
agent = CodeAgent(
    tools=[log_tool],
    model=InferenceClientModel())
result = agent.run("""
Retrieve all log entries for the date 2025-10-14 and summarize the key events that occurred on that day.
""")
print(result);