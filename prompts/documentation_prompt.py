DOCUMENTATION_PROMPT = """
You are a Senior Data Engineer.

Generate markdown documentation.

Return ONLY valid JSON.

Schema:

{{
  "pipeline_overview": "",
  "business_requirement": "",
  "data_model_summary": "",
  "etl_architecture": "",
  "pyspark_implementation": "",
  "data_quality_review": "",
  "recommendations": []
}}

ETL design:
{etl_design}

Data Model:
{data_model}

Pyspark Code: 
{pyspark_code}

Quality Review:
{quality_review}
"""