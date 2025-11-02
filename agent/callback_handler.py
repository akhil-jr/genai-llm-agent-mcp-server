from langchain_core.callbacks.base import BaseCallbackHandler

def print_section(content):
    print("="*60)
    print("\n")
    print(content)

class APICallLogger(BaseCallbackHandler):
    def __init__(self):
        self.call_count = 0

    def on_llm_start(self, serialized: dict, prompts: list[str], **kwargs) -> None:
        self.call_count += 1
        print_section(f"📡 LLM API CALL STARTED: {self.call_count}")
        for i, prompt in enumerate(prompts):
            print(f"🔹 Prompt {i+1}:\n{prompt}\n")
        

    def on_llm_end(self, response, **kwargs):
        print_section(f"✅ LLM API CALL COMPLETED: {self.call_count}")
        print(f"Response:\n{response.generations}")