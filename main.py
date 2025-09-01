from context import SupportContext
from agents import BillingAgent, TechAgent, GeneralAgent
from triage import TriageAgent

def main():
    print("🎓 Welcome to the Support Agent System")

    name = input("Enter your name: ")
    premium_input = input("Are you a premium user? (yes/no): ").strip().lower()
    is_premium = premium_input == "yes"

    context = SupportContext(name=name, is_premium_user=is_premium)

    billing_agent = BillingAgent()
    tech_agent = TechAgent()
    general_agent = GeneralAgent()
    triage_agent = TriageAgent(billing_agent, tech_agent, general_agent)

    while True:
        user_input = input("\n🧾 How can I assist you today? (type 'exit' or 'quit' to quit)\n> ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        selected_agent = triage_agent.route(context, user_input)
        print(f"\n🔀 Routed to {selected_agent.name}")

        tool_executed = False
        for tool in selected_agent.tools:
            if tool.is_enabled(context):
                try:
                    result = tool.run(context)
                    print(f"\n✅ Output: {result}")
                except ValueError as e:
                    print(f"\n{e}")
                tool_executed = True
                break

        if not tool_executed:
            print("\n❌ No tool available or applicable for your request.")

if __name__ == "__main__":
    main()