import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)

project_name = "datascience_project"

list_of_files = [   # ✅ fixed variable name
    f"src/{project_name}/__init__.py",   # ❌ was 'scr' → ✅ 'src'
    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/components/data_ingestion.py",
    f"src/{project_name}/components/data_transformation.py",
    f"src/{project_name}/components/model_trainer.py",
    f"src/{project_name}/components/model_monitoring.py",  # typo fixed
    f"src/{project_name}/pipeline/__init__.py",
    f"src/{project_name}/pipeline/training_pipeline.py",
    f"src/{project_name}/pipeline/prediction_pipeline.py",  # structure fix
    f"src/{project_name}/exception.py",
    f"src/{project_name}/logger.py",
    f"src/{project_name}/utils.py",
    "app.py",
    "Dockerfile",        # ❌ was Docker.py
    "requirements.txt",  # ❌ was requirements.py
    "setup.py"
]

for filepath in list_of_files:
    filepath = Path(filepath)

    filedir = filepath.parent

    # Create directory
    if filedir != Path(""):
        filedir.mkdir(parents=True, exist_ok=True)
        logging.info(f"Creating directory: {filedir}")

    # Create file
    if (not filepath.exists()) or (filepath.stat().st_size == 0):
        filepath.touch()
        logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filepath.name} already exists")