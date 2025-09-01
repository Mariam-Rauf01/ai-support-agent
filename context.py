from pydantic import BaseModel

class SupportContext(BaseModel):
    name: str
    is_premium_user: bool
    issue_type: str = ""