# ============================================================
# 文件作用：创建教师统一样例数据库，并提供两个只读查询函数。
# 模型只能提交受控筛选参数，不能直接提交 SQL 或修改数据库。
# ============================================================

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path
from typing import Any

from course_paths import WEEK_DIR


DATA_DIR = WEEK_DIR / "data"
DATABASE_PATH = DATA_DIR / "sample_projects.db"
SEED_PATH = DATA_DIR / "sample_projects_seed.csv"


# 代码块一：从独立 CSV 读取建库种子，不把业务数据硬编码在 Python 中。
# CSV 只负责在数据库缺失或需要复位时提供初始记录；实际查询始终读取 SQLite。
def _load_seed_projects(seed_path: Path = SEED_PATH) -> list[tuple[Any, ...]]:
    if not seed_path.is_file():
        raise FileNotFoundError(f"缺少数据库种子文件：{seed_path}")
    with seed_path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    required = {
        "project_id", "name", "direction", "status", "description",
        "next_milestone", "owner",
    }
    if not rows or set(rows[0]) != required:
        raise ValueError("数据库种子文件字段不完整")
    return [
        (
            int(row["project_id"]), row["name"], row["direction"], row["status"],
            row["description"], row["next_milestone"], row["owner"],
        )
        for row in rows
    ]


# 代码块二：用独立种子文件创建或复位 SQLite，便于恢复统一课堂数据。
def initialize_sample_database(path: Path = DATABASE_PATH) -> Path:
    """由 CSV 种子创建 SQLite；重复运行时保持相同内容。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    projects = _load_seed_projects()
    with sqlite3.connect(path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS projects (
                project_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                direction TEXT NOT NULL,
                status TEXT NOT NULL,
                description TEXT NOT NULL,
                next_milestone TEXT NOT NULL,
                owner TEXT NOT NULL
            )
            """
        )
        connection.execute("DELETE FROM projects")
        connection.executemany(
            """
            INSERT INTO projects
            (project_id, name, direction, status, description, next_milestone, owner)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            projects,
        )
        connection.commit()
    return path


# 代码块三：以只读方式连接数据库，阻止增删改操作。
def _connect_read_only(path: Path = DATABASE_PATH) -> sqlite3.Connection:
    path = Path(path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"示例数据库不存在：{path}")
    connection = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    return connection


# 代码块四：按允许字段筛选项目，使用参数化查询避免拼接 SQL。
def search_projects(
    keyword: str = "",
    direction: str = "",
    status: str = "",
    limit: int = 5,
    path: Path = DATABASE_PATH,
) -> dict[str, Any]:
    """按允许的筛选项查询项目，不接受模型直接传入 SQL。"""
    keyword = keyword.strip()
    direction = direction.strip()
    status = status.strip()
    limit = max(1, min(int(limit), 10))
    conditions: list[str] = []
    parameters: list[Any] = []
    if keyword:
        conditions.append("(name LIKE ? OR description LIKE ?)")
        like = f"%{keyword}%"
        parameters.extend([like, like])
    if direction:
        conditions.append("direction = ?")
        parameters.append(direction)
    if status:
        conditions.append("status = ?")
        parameters.append(status)
    where = " WHERE " + " AND ".join(conditions) if conditions else ""
    query = (
        "SELECT project_id, name, direction, status, description "
        f"FROM projects{where} ORDER BY project_id LIMIT ?"
    )
    parameters.append(limit)
    with _connect_read_only(path) as connection:
        rows = [dict(row) for row in connection.execute(query, parameters).fetchall()]
    return {"ok": True, "filters": {"keyword": keyword, "direction": direction, "status": status}, "count": len(rows), "projects": rows}


# 代码块五：根据项目编号读取一条完整记录。
def get_project_detail(project_id: int, path: Path = DATABASE_PATH) -> dict[str, Any]:
    """按项目编号读取一条完整记录。"""
    with _connect_read_only(path) as connection:
        row = connection.execute(
            """
            SELECT project_id, name, direction, status, description,
                   next_milestone, owner
            FROM projects WHERE project_id = ?
            """,
            (int(project_id),),
        ).fetchone()
    if row is None:
        return {"ok": False, "project_id": int(project_id), "error": "未找到该项目"}
    return {"ok": True, "project": dict(row)}
