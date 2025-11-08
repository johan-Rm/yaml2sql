from pathlib import Path

import yaml

try:
    from .utils import to_snake_case
except ImportError:
    from utils import to_snake_case


def read_yaml_files(input_dir: Path) -> dict:
    data = {}
    for file_path in sorted(input_dir.glob("*.yml")) + sorted(input_dir.glob("*.yaml")):
        with open(file_path, "r") as f:
            try:
                content = yaml.safe_load(f)
                table_name = to_snake_case(file_path.stem)
                data[table_name] = content
            except yaml.YAMLError as e:
                raise RuntimeError(
                    f"Erreur lors du parsing de {file_path.name}: {str(e)}"
                )
    return data
