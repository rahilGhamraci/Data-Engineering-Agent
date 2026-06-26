#shared memory.
from dataclasses import dataclass

@dataclass
class PipelineState:

    user_request: str

    clarifications: str = ""

    data_model: str = ""

    etl_design: str = ""

    pyspark_code: str = ""

    quality_review: str = ""

    documentation: str = ""