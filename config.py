from pathlib import Path
from typing import Any, Dict, Union

import yaml


def load_config(config_path: Union[str, "Path"] = "configs/config.dev.yaml") -> Dict[str, Any]:
    """
    从 YAML 文件加载配置。
    默认配置路径相对于项目的 face_race_service 根目录：
      face_race_service/configs/config.dev.yaml
    """
    # 当前文件路径：face_race_service/training_service/app/utils/config.py
    # 项目根（face_race_service）在向上 3 级目录
    project_root = Path(__file__).resolve().parents[3]

    candidate = Path(config_path)
    if not candidate.is_absolute():
        candidate = project_root / candidate

    if not candidate.is_file():
        raise FileNotFoundError(f"Config file not found: {candidate}")

    with candidate.open("r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    return cfg or {}




