from __future__ import annotations

import os
from pathlib import Path

from google_fde_lab.factory import build_full_service
from google_fde_lab.model_clients import VertexAIGenerationClient

ROOT = Path(__file__).resolve().parents[2]
project = os.environ["GOOGLE_CLOUD_PROJECT"]
location = os.environ["GOOGLE_CLOUD_LOCATION"]
model = os.environ["GOOGLE_GENAI_MODEL"]
client = VertexAIGenerationClient(project, location, model)
try:
    service = build_full_service(ROOT / "data/knowledge_base", client)
    print(service.answer("Check ticket INC-42 and summarize authorized evidence"))
finally:
    client.close()
