from sqlalchemy import create_engine, inspect

engine = create_engine(
    f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
)

def get_table_schema():
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    schema_text = ""
    for t in tables:
        schema_text += f"\n表名：{t}\n"
        cols = inspector.get_columns(t)
        for c in cols:
            schema_text += f"字段：{c['name']}，类型：{c['type']}\n"
    return schema_text
