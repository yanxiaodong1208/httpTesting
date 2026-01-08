import os.path
import yaml


def yaml_read(file_path) :
    """读取yaml文件"""
    if not os.path.exists(file_path) :
        raise FileNotFoundError(f"YAML 文件不存在: {file_path}")
    with open(file_path, 'r') as f :
        return yaml.safe_load(f)


def write_yaml(file_path: str, data: dict) :
    """写入YAML文件"""
    with open(file_path, "w", encoding="utf-8") as f :
        yaml.safe_dump(data, f, allow_unicode=True)
