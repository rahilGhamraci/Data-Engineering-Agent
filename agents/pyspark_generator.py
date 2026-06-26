from prompts.pyspark_prompt import PYSPARK_PROMPT
from utils.parser import  parse_pyspark_response


class PysparkGeneratorAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, state):
        prompt = PYSPARK_PROMPT.format(
            request=state.user_request,
            data_model=state.data_model,
            etl_design=state.etl_design
        )

        #state.pyspark_code = self.llm.invoke(prompt)

        response = self.llm.invoke(prompt)

        print(response)
        state.pyspark_code = parse_pyspark_response(response)

        print(type(state.pyspark_code))
        print(state.pyspark_code.keys())
        return state