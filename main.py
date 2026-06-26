from dotenv import load_dotenv
import os

from services.llm_service import LLMService

from agents.clarifier import ClarifierAgent
from agents.modeler import ModelerAgent
from agents.etl_designer import EtlAgent
from agents.pyspark_generator import PysparkGeneratorAgent
from agents.quality_reviewer import QualityReviewerAgent
from agents.documenter import DocumenterAgent
from agents.orchestrator import PipelineOrchestrator

from models.state import PipelineState


def main():

    load_dotenv()
    groq_api_key = os.getenv("GROQ_API_KEY")

    llm = LLMService(groq_api_key)

    clarifier = ClarifierAgent(llm)
    modeler = ModelerAgent(llm)
    etl = EtlAgent(llm)
    spark = PysparkGeneratorAgent(llm)
    quality = QualityReviewerAgent(llm)
    documenter = DocumenterAgent(llm)

    orchestrator = PipelineOrchestrator(
        clarifier=clarifier,
        modeler=modeler,
        etl=etl,
        spark=spark,
        quality=quality,
        documenter=documenter
    )

    print("\n==============================")
    print("DATA ENGINEERING AGENT STARTED")
    print("==============================\n")

    # ---------------- INPUT ----------------
    request = input("Describe your data pipeline needs:\n")

    # ---------------- PHASE 1 ----------------
    print("\n[PHASE 1] Clarification Agent Running...\n")

    state = orchestrator.run_clarification(request)

    print("\n========== CLARIFICATION QUESTIONS ==========\n")
    print(state.clarifications)

    answers = input("\nYour answers:\n> ")
    state.clarifications = answers

    # ---------------- PHASE 2 ----------------
    print("\n[PHASE 2] Running Full Pipeline...\n")

    print("\n[1/5] Modeler Agent Running...")
    state = orchestrator.modeler.run(state)
    print("✓ Data Model Generated\n")

    print("[2/5] ETL Designer Running...")
    state = orchestrator.etl.run(state)
    print("✓ ETL Design Generated\n")

    print("[3/5] PySpark Generator Running...")
    state = orchestrator.spark.run(state)
    print("✓ PySpark Code Generated\n")

    print("[4/5] Quality Reviewer Running...")
    state = orchestrator.quality.run(state)
    print("✓ Quality Review Completed\n")

    print("[5/5] Documenter Running...")
    state = orchestrator.documenter.run(state)
    print("✓ Documentation Generated\n")

    # ---------------- OUTPUT ----------------
    print("\n==============================")
    print("FINAL OUTPUT")
    print("==============================\n")

    print("\n========== DATA MODEL ==========\n")
    print(state.data_model)

    print("\n========== ETL DESIGN ==========\n")
    print(state.etl_design)

    print("\n========== PYSPARK ==========\n")
    print(state.pyspark_code)

    print("\n========== QUALITY REVIEW ==========\n")
    print(state.quality_review)

    print("\n========== DOCUMENTATION ==========\n")
    print(state.documentation)

    print("\n==============================")
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("==============================\n")


if __name__ == "__main__":
    main()