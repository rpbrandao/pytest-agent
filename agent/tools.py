"""
agent/tools.py
LangChain tools used by the pytest generation agent.
"""

import ast
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Optional

from langchain.tools import tool


# ──────────────────────────────────────────────
# Tool: read Python file
# ──────────────────────────────────────────────

@tool
def read_python_file(file_path: str) -> str:
    """
    Read the contents of a Python source file.

    Args:
        file_path: Absolute or relative path to the .py file.

    Returns:
        The file contents as a string, or an error message.
    """
    path = Path(file_path)
    if not path.exists():
        return f"ERROR: File not found: {file_path}"
    if path.suffix != ".py":
        return f"ERROR: Not a Python file: {file_path}"
    try:
        return path.read_text(encoding="utf-8")
    except Exception as e:
        return f"ERROR reading file: {e}"


# ──────────────────────────────────────────────
# Tool: extract function signatures
# ──────────────────────────────────────────────

@tool
def extract_function_signatures(source_code: str) -> str:
    """
    Parse Python source code and extract all public function and class definitions.
    Returns a structured summary useful for planning test cases.

    Args:
        source_code: Python source code as a string.

    Returns:
        A structured text summary of functions and classes found.
    """
    try:
        tree = ast.parse(source_code)
    except SyntaxError as e:
        return f"ERROR: Invalid Python syntax: {e}"

    results = []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            # Get argument names and defaults
            args = [arg.arg for arg in node.args.args]
            defaults = [ast.unparse(d) for d in node.args.defaults]
            # Align defaults to the end of args
            padded_defaults = [""] * (len(args) - len(defaults)) + defaults
            arg_strs = [
                f"{a}={d}" if d else a
                for a, d in zip(args, padded_defaults)
            ]

            # Get docstring
            docstring = ast.get_docstring(node) or ""
            doc_line = f"  docstring: {docstring[:120]}" if docstring else ""

            results.append(
                f"FUNCTION: {node.name}({', '.join(arg_strs)})"
                + (f"\n{doc_line}" if doc_line else "")
            )

        elif isinstance(node, ast.ClassDef) and not node.name.startswith("_"):
            methods = [
                m.name for m in ast.walk(node)
                if isinstance(m, ast.FunctionDef) and not m.name.startswith("_")
            ]
            results.append(f"CLASS: {node.name}\n  methods: {', '.join(methods)}")

    if not results:
        return "No public functions or classes found."
    return "\n\n".join(results)


# ──────────────────────────────────────────────
# Tool: write test file
# ──────────────────────────────────────────────

@tool
def write_test_file(test_code: str, output_path: str) -> str:
    """
    Write the generated pytest test code to a file.

    Args:
        test_code: The complete Python test code to write.
        output_path: Path where the test file should be saved.

    Returns:
        Success message or error description.
    """
    # Strip accidental markdown code fences
    code = test_code.strip()
    if code.startswith("```"):
        lines = code.splitlines()
        code = "\n".join(
            line for line in lines
            if not line.strip().startswith("```")
        ).strip()

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        path.write_text(code, encoding="utf-8")
        return f"SUCCESS: Test file written to {output_path} ({len(code)} characters)"
    except Exception as e:
        return f"ERROR writing file: {e}"


# ──────────────────────────────────────────────
# Tool: validate test file syntax
# ──────────────────────────────────────────────

@tool
def validate_python_syntax(code: str) -> str:
    """
    Validate that the given code is syntactically valid Python.

    Args:
        code: Python source code string.

    Returns:
        'VALID' if syntax is correct, or the SyntaxError details.
    """
    try:
        ast.parse(code)
        return "VALID"
    except SyntaxError as e:
        return f"SYNTAX ERROR at line {e.lineno}: {e.msg}\n  {e.text}"


# ──────────────────────────────────────────────
# Tool: dry-run pytest (collect only)
# ──────────────────────────────────────────────

@tool
def dry_run_pytest(test_file_path: str) -> str:
    """
    Run pytest in collect-only mode to check if tests are valid and discoverable.
    Does NOT execute the tests, just checks they can be parsed and collected.

    Args:
        test_file_path: Path to the test file.

    Returns:
        pytest collection output or error details.
    """
    path = Path(test_file_path)
    if not path.exists():
        return f"ERROR: File not found: {test_file_path}"

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", str(path), "--collect-only", "-q"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        output = result.stdout + result.stderr
        if result.returncode == 0:
            return f"COLLECTION OK:\n{output.strip()}"
        else:
            return f"COLLECTION FAILED (exit {result.returncode}):\n{output.strip()}"
    except subprocess.TimeoutExpired:
        return "ERROR: pytest timed out during collection"
    except Exception as e:
        return f"ERROR running pytest: {e}"


# ──────────────────────────────────────────────
# Export all tools as a list
# ──────────────────────────────────────────────

ALL_TOOLS = [
    read_python_file,
    extract_function_signatures,
    write_test_file,
    validate_python_syntax,
    dry_run_pytest,
]
