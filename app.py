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

from flask import Flask, render_template
from flask import request
from flask import jsonify



app = Flask(__name__)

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

current_state = None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/clarify", methods=["POST"])
def clarify():

    global current_state

    user_request = request.json["request"]

    current_state = orchestrator.run_clarification(
        user_request
    )

    return jsonify({
        "questions": current_state.clarifications
    })


@app.route("/generate", methods=["POST"])
def generate():

    try:

        global current_state

        answers = request.json["answers"]

        current_state.clarifications = answers

        current_state = orchestrator.run_pipeline(
            current_state
        )

        return jsonify({
            "success": True,
            "data_model": current_state.data_model,
            "etl_design": current_state.etl_design,
            "pyspark_code": current_state.pyspark_code,
            "quality_review": current_state.quality_review,
            "documentation": current_state.documentation
        }), 200

    except ValueError as e:
        print(str(e))
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400

    except RuntimeError as e:
        print(str(e))
        return jsonify({
            "success": False,
            "error": str(e)
        }), 502

    except Exception as e:
        print(str(e))
        return jsonify({
            "success": False,
            "error": f"Internal Server Error: {str(e)}"
        }), 500

if __name__ == "__main__":
    app.run(debug=True)