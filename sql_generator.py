from pathlib import Path


def build_create_table_sql(table_name: str, columns: list[str], origin: str) -> str:
    sql = [f"-- Table générée depuis {origin}"]
    sql.append(f"CREATE TABLE IF NOT EXISTS {table_name} (")
    sql.append(",\n".join(columns))
    sql.append(");\n")
    return "\n".join(sql)


def write_sql_file(sql_lines: list[str], output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        f.write("\n".join(sql_lines))
