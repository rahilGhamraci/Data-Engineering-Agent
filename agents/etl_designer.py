from prompts.etl_prompt import ETL_PROMPT
from utils.parser import extract_json


class EtlAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, state):
        prompt = ETL_PROMPT.format(
            request=state.user_request,
            data_model=state.data_model,
            clarifications=state.clarifications
        )

        #state.etl_design = self.llm.invoke(prompt)

        response = self.llm.invoke(prompt)
        state.etl_design = extract_json(response)

        print(type(state.etl_design))
        print(state.etl_design.keys())
        return state