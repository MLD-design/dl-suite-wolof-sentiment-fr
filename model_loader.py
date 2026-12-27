import os
from huggingface_hub import hf_hub_download

HF_REPO_ID = "MouhamadouLamineDiouf/dl-suite-wolof-sentiment-fr-models"


def assurer_modele_local(local_path: str, hf_filename: str) -> str:
  """Télécharge le modèle depuis Hugging Face uniquement s'il n'est pas déjà en local."""
  if os.path.exists(local_path):
    return local_path
  os.makedirs(os.path.dirname(local_path), exist_ok=True)
  return hf_hub_download(
      repo_id=HF_REPO_ID,
      filename=hf_filename,
      repo_type="model",
      local_dir="models",
  )