from models.state import PipelineState


class PipelineOrchestrator:

    def __init__(self, clarifier, modeler, etl, spark, quality, documenter):
        self.clarifier = clarifier
        self.modeler = modeler
        self.etl = etl
        self.spark = spark
        self.quality = quality
        self.documenter = documenter
    
    #Phase 1
    def run_clarification(self, request):
        state = PipelineState(user_request=request)
        state = self.clarifier.run(state)
        return state
    
    #Phase 2
    def run_pipeline(self, state):
        state = self.modeler.run(state)
        state = self.etl.run(state)
        state = self.spark.run(state)
        state = self.quality.run(state)
        state = self.documenter.run(state)
        return state