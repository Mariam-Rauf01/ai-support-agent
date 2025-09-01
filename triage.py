from context import SupportContext
from agents import BillingAgent, TechAgent, GeneralAgent

class TriageAgent:
    def __init__(self, billing_agent, tech_agent, general_agent):
        self.billing_agent = billing_agent
        self.tech_agent = tech_agent
        self.general_agent = general_agent

    def route(self, context: SupportContext, user_input: str):
        lowered = user_input.lower()
        if any(word in lowered for word in ["refund", "money back", "billing", "invoice", "payment", "history"]):
            context.issue_type = "billing"
            print("➡️  Handoff: TriageAgent → BillingAgent")
            return self.billing_agent
        elif any(word in lowered for word in ["restart", "internet", "wifi", "technical", "connection", "service"]):
            context.issue_type = "technical"
            print("➡️  Handoff: TriageAgent → TechAgent")
            return self.tech_agent
        elif "reset" in lowered and "password" in lowered:
            context.issue_type = user_input
            print("➡️  Handoff: TriageAgent → GeneralAgent (Password Reset)")
            return self.general_agent
        else:
            context.issue_type = user_input
            print("➡️  Handoff: TriageAgent → GeneralAgent")
            return self.general_agentp