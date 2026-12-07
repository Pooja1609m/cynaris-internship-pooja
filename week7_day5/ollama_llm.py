
import requests
from pandasai.llm.base import LLM


class OllamaLLM(LLM):
    def __init__(
        self,
        model="qwen2.5:3b",
        base_url="http://localhost:11434"
    ):
        self.model = model
        self.base_url = base_url.rstrip("/")

    @property
    def type(self):
        return "ollama"

    def call(self, instruction, context=None):
        if hasattr(instruction, "to_string"):
            prompt = instruction.to_string()
        else:
            prompt = str(instruction)

        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()
        return response.json().get("response", "")
