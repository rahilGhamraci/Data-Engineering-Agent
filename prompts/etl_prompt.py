ETL_PROMPT = """
You are a Senior Data Engineer.

Analyze the user's request and design an ETL pipeline.

Return ONLY valid JSON.

Schema:

{{
  "source": {{
    "type": "",
    "location": ""
  }},
  "ingestion": [
    ""
  ],
  "transformations": [
    ""
  ],
  "storage": {{
    "type": "",
    "location": ""
  }},
  "reporting_layer": [
    ""
  ]
}}

User Request:
{request}

Clarifications:
{clarifications}

Data Model:
{data_model}
"""