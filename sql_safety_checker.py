import sqlparse

DANGER_KEYWORDS = {"drop", "alter", "delete", "truncate", "rename"}

def is_safe_sql(sql: str) -> tuple[bool, str]:
    parsed = sqlparse.parse(sql.lower())[0]
    tokens = [str(t) for t in parsed.flatten()]
    for kw in DANGER_KEYWORDS:
        if kw in tokens:
            return False, "拦截高危写操作语句"
    # 只允许 select
    if parsed.get_type() != "SELECT":
        return False, "仅允许 SELECT 查询"
    return True, "安全"
