from app.services.ai_provider import AIProvider


class OpenAIProvider(AIProvider):

    def ask(self, prompt: str) -> str:
        return "ارتباط با OpenAI هنوز فعال نشده است."