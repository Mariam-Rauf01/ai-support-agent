# my_agents.py
from typing import List
from tools import Tool, RefundTool, BillingHistoryTool, RestartServiceTool, PasswordResetTool, FAQTool

# --- Base Agent ---
class Agent:
    def __init__(self, name: str, tools: List[Tool]):
        self.name = name
        self.tools = tools

    def handle(self, query: str) -> str:
        """Try each tool in order until one gives a result"""
        for tool in self.tools:
            try:
                result = tool.run(query)
                return f"[{self.name}] {result}"
            except Exception as e:
                return f"Error in {tool.name}: {str(e)}"
        return f"{self.name} could not handle: {query}"


# --- Specialized Agents ---
class BillingAgent(Agent):
    def __init__(self):
        super().__init__(name="BillingAgent", tools=[RefundTool(), BillingHistoryTool()])


class TechAgent(Agent):
    def __init__(self):
        super().__init__(name="TechAgent", tools=[RestartServiceTool()])


class GeneralAgent(Agent):
    def __init__(self):
        super().__init__(name="GeneralAgent", tools=[PasswordResetTool(), FAQTool()])
