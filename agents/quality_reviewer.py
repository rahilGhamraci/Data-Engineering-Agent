from prompts.quality_prompt import QUALITY_PROMPT
from utils.parser import extract_json 



class QualityReviewerAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, state):
        prompt = QUALITY_PROMPT.format(
            etl_design=state.etl_design,
            data_model=state.data_model,
            pyspark_code=state.pyspark_code
        )

        #state.quality_review = self.llm.invoke(prompt)

        response = self.llm.invoke(prompt)
        state.quality_review = extract_json(response)

        print(type(state.quality_review))
        print(state.quality_review.keys())
        return state