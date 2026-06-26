QUALITY_PROMPT = """
You are a Senior Data Engineer.

Review the generated ETL pipeline, the Data Model and the Pyspark code.

Return ONLY valid JSON.

Schema:

{{
  "completeness_issues": [],
  "performance_concerns": [],
  "missing_validations": [],
  "security_risks": [],
  "recommendations": []
}}

ETL design:
{etl_design}

Data Model:
{data_model}

Pyspark Code: 
{pyspark_code}
"""