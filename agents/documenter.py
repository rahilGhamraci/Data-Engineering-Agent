from prompts.documentation_prompt import DOCUMENTATION_PROMPT
from utils.parser import extract_json 



class DocumenterAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, state):
        prompt = DOCUMENTATION_PROMPT.format(
            etl_design=state.etl_design,
            data_model=state.data_model,
            pyspark_code=state.pyspark_code,
            quality_review=state.quality_review
        )

        state.documentation = self.llm.invoke(prompt)

        response = self.llm.invoke(prompt)
        state.documentation = extract_json(response)

        print(type(state.documentation))
        print(state.documentation.keys())
        return state