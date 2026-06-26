import json
import re


def extract_json(text):

    text = text.strip()

    text = re.sub(r"^```json", "", text)
    text = re.sub(r"```$", "", text)

    return json.loads(text.strip())

def parse_pyspark_response(text):

    parts = text.split("CODE:")

    metadata = parts[0]
    code = parts[1].strip()

    filename = metadata.split("FILENAME:")[1] \
                       .split("DESCRIPTION:")[0] \
                       .strip()

    description = metadata.split("DESCRIPTION:")[1] \
                          .strip()

    return {
        "filename": filename,
        "description": description,
        "code": code
    }