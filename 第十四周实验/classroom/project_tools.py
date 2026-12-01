# 教学说明：本文件用于三个受控项目工具：读取文件、精确替换文本和运行测试。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

"""三个受控项目工具：读取文件、精确替换文本和运行测试。"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


TOOL_SCHEMAS = [
    {
        "name": "read_project_file",
        "description": "读取样例项目内的 UTF-8 文本文件。",
        "parameters": {"path": "相对于样例项目的文件路径"},
    },
    {
        "name": "replace_project_text",
        "description": "在样例项目文件中把唯一出现的旧文本精确替换为新文本。",
        "parameters": {"path": "相对路径", "old_text": "旧文本", "new_text": "新文本"},
    },
    {
        "name": "run_project_tests",
        "description": "运行样例项目全部 unittest，并返回退出码与终端输出。",
        "parameters": {},
    },
]


@dataclass
class ProjectTools:
    root: Path

    def __post_init__(self) -> None:
        self.root = self.root.resolve()

    def _safe_path(self, relative_path: str) -> Path:
        if not relative_path or Path(relative_path).is_absolute():
            raise ValueError("必须提供项目内的相对路径")
        candidate = (self.root / relative_path).resolve()
        try:
            candidate.relative_to(self.root)
        except ValueError as exc:
            raise ValueError("拒绝访问样例项目之外的路径") from exc
        return candidate

    def read_project_file(self, path: str) -> dict[str, Any]:
        target = self._safe_path(path)
        if not target.is_file():
            raise FileNotFoundError(f"文件不存在：{path}")
        text = target.read_text(encoding="utf-8")
        return {"success": True, "path": path, "content": text}

    def replace_project_text(
        self, path: str, old_text: str, new_text: str
    ) -> dict[str, Any]:
        target = self._safe_path(path)
        if target.suffix != ".py":
            raise ValueError("课堂工具只允许修改 .py 文件")
        text = target.read_text(encoding="utf-8")
        count = text.count(old_text)
        if count != 1:
            raise ValueError(f"旧文本必须恰好出现一次，实际出现 {count} 次")
        target.write_text(text.replace(old_text, new_text, 1), encoding="utf-8")
        return {
            "success": True,
            "path": path,
            "replacements": 1,
            "old_text": old_text,
            "new_text": new_text,
        }

    def run_project_tests(self) -> dict[str, Any]:
        proc = subprocess.run(
            [
                sys.executable,
                "-B",
                "-m",
                "unittest",
                "discover",
                "-s",
                str(self.root),
                "-p",
                "test_*.py",
                "-v",
            ],
            cwd=self.root,
            text=True,
            capture_output=True,
            timeout=30,
            encoding="utf-8",
            errors="replace",
        )
        output = (proc.stdout + proc.stderr).strip()
        return {
            "success": proc.returncode == 0,
            "returncode": proc.returncode,
            "output": output,
        }

    def call(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        if name == "read_project_file":
            return self.read_project_file(**arguments)
        if name == "replace_project_text":
            return self.replace_project_text(**arguments)
        if name == "run_project_tests":
            if arguments:
                raise ValueError("run_project_tests 不接受参数")
            return self.run_project_tests()
        raise ValueError(f"未知工具：{name}")
