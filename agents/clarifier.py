from prompts.clarifier_prompt import CLARIFIER_PROMPT


class ClarifierAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, state):
        prompt = CLARIFIER_PROMPT.format(
            request=state.user_request
        )

        state.clarifications = self.llm.invoke(prompt)
        return state