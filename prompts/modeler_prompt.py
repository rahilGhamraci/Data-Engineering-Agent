MODELER_PROMPT = """
You are a Principal Data Architect.

Generate a relational data model.

Return ONLY valid JSON.

Schema:

{{
  "entities": [
    {{
      "name": "",
      "attributes": [],
      "primary_key": "",
      "foreign_keys": [
        {{
          "column": "",
          "references": ""
        }}
      ]
    }}
  ],
  "relationships": [
    {{
      "from": "",
      "to": "",
      "type": ""
    }}
  ]
}}

User Request:
{request}

Clarification Answers:
{clarifications}
"""