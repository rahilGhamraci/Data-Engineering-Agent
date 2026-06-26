from utils.parser import extract_json
from prompts.modeler_prompt import MODELER_PROMPT


class ModelerAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, state):
        prompt = MODELER_PROMPT.format(
            request=state.user_request,
            clarifications=state.clarifications
        )

        #state.data_model = self.llm.invoke(prompt)

        response = self.llm.invoke(prompt)
        print(response)
        state.data_model = extract_json(response)
        print(state.data_model.keys())
        print(type(state.data_model))
        return state