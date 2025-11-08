from pathlib import Path

try:
    from .parser import parse_yaml_to_columns
    from .reader import read_yaml_files
    from .sql_generator import build_create_table_sql, write_sql_file
except ImportError:
    # Support for direct execution
    from parser import parse_yaml_to_columns
    from reader import read_yaml_files
    from sql_generator import build_create_table_sql, write_sql_file


def convert_yaml_to_sql(input_dir: str, output_dir: str) -> None:
    input_path = Path(input_dir)
    output_path = Path(output_dir) / "schema.sql"

    if not input_path.exists():
        return

    parsed_files = read_yaml_files(input_path)
    sql_lines = []

    for table_name, content in parsed_files.items():
        columns = parse_yaml_to_columns(content)
        sql = build_create_table_sql(table_name, columns, origin=f"{table_name}.yaml")
        sql_lines.append(sql)

    write_sql_file(sql_lines, output_path)
