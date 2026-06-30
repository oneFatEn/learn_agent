from .readFile import READ_FILE_SCHEMA, read_file

TOOLS = [
    READ_FILE_SCHEMA,
]

TOOL_FUNCS = {"read_file": read_file}
