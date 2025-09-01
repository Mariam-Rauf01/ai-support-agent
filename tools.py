from abc import ABC, abstractmethod
import time
from context import SupportContext

class Tool(ABC):
    name: str
    description: str

    @abstractmethod
    def is_enabled(self, context: SupportContext) -> bool:
        pass

    @abstractmethod
    def run(self, context: SupportContext) -> str:
        pass

    def guard_output(self, output: str):
        forbidden_words = ["sorry", "apologize"]
        for word in forbidden_words:
            if word in output.lower():
                raise ValueError(f"🚫 Output contains forbidden word: '{word}'")
        return output

    def stream_events(self, action: str):
        print(f"🔄 {action}", end='', flush=True)
        for _ in range(3):
            print(".", end='', flush=True)
            time.sleep(0.4)
        print(" ✅")

class RefundTool(Tool):
    name = "refund"
    description = "Issue a refund to the premium user."

    def is_enabled(self, context: SupportContext) -> bool:
        return context.is_premium_user

    def run(self, context: SupportContext) -> str:
        self.stream_events("Processing refund")
        output = f"Refund issued successfully to {context.name}."
        return self.guard_output(output)

class BillingHistoryTool(Tool):
    name = "billing_history"
    description = "Show the user's billing history."

    def is_enabled(self, context: SupportContext) -> bool:
        return True

    def run(self, context: SupportContext) -> str:
        self.stream_events("Fetching billing history")
        output = "You can view your billing history in your account dashboard under 'Billing'."
        return self.guard_output(output)

class RestartServiceTool(Tool):
    name = "restart_service"
    description = "Restart the user's service"

    def is_enabled(self, context: SupportContext) -> bool:
        return context.issue_type == "technical"

    def run(self, context: SupportContext) -> str:
        self.stream_events("Restarting service")
        output = f"Service restarted for {context.name}."
        return self.guard_output(output)

class PasswordResetTool(Tool):
    name = "reset_password"
    description = "Help the user reset their password."

    def is_enabled(self, context: SupportContext) -> bool:
        return "reset" in context.issue_type.lower() and "password" in context.issue_type.lower()

    def run(self, context: SupportContext) -> str:
        self.stream_events("Resetting password")
        output = "To reset your password, go to the settings page and click 'Reset Password'."
        return self.guard_output(output)

class FAQTool(Tool):
    name = "faq"
    description = "Answer general user questions."

    faqs = {
        "reset my password": "To reset your password, go to the settings page and click 'Reset Password'.",
        "billing history": "You can view your billing history in your account dashboard under 'Billing'.",
        "contact support": "You can contact support by emailing support@example.com.",
        "graphic design": "To start with graphic design, try free online tutorials or enroll in a beginner course.",
        "benefits of bananas": "Bananas are rich in potassium and fiber, and are great for energy."
    }

    def is_enabled(self, context: SupportContext) -> bool:
        return True

    def run(self, context: SupportContext) -> str:
        self.stream_events("Fetching FAQs")
        user_input = context.issue_type.lower() if context.issue_type else ""
        for key, answer in self.faqs.items():
            if key in user_input:
                return self.guard_output(answer)
        output = "Here are some frequently asked questions:\n" + "\n".join(
            f"- {q.capitalize()}?" for q in self.faqs.keys()
        )
        return self.guard_output(output)