import os

# 限制根目录，防越权读任意文件
BASE_DIR = os.getcwd()


def read_file(path: str) -> str:
    full_path = os.path.abspath(os.path.join(BASE_DIR, path))
    if not full_path.startswith(BASE_DIR):
        return f"拒绝: 路径越界 {path}"
    if not os.path.isfile(full_path):
        return f"错误: 文件不存在 {path}"
    try:
        with open(full_path, encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"读取失败: {e}"


READ_FILE_SCHEMA = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "读取指定路径文本文件内容",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "相对文件路径，如 notes/a.tx"}
            },
            "required": ["path"],
        },
    },
}
