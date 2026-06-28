"""Inject Google-style docstrings without altering function bodies or inline comments."""

from __future__ import annotations

import ast
import re
import textwrap
from typing import Iterable

PARAM_HINTS: dict[str, str] = {
    "nums": "Input list of integers.",
    "target": "Target integer value.",
    "n": "Size or count parameter.",
    "s": "Input string.",
    "t": "Second input string.",
    "word": "Input word or string token.",
    "words": "List of words or strings.",
    "strs": "List of strings to process.",
    "grid": "2D grid as a list of lists.",
    "board": "2D board as a list of lists.",
    "matrix": "2D matrix as a list of lists.",
    "height": "List of bar heights or elevation values.",
    "intervals": "List of intervals, each as [start, end].",
    "root": "Root node of a binary tree.",
    "head": "Head node of a linked list.",
    "l1": "First linked list head node.",
    "l2": "Second linked list head node.",
    "node": "Current tree or graph node.",
    "p": "First tree node reference.",
    "q": "Second tree node reference.",
    "k": "Count or kth-element index.",
    "val": "Integer value to insert, store, or compare.",
    "key": "Key for lookup or storage.",
    "value": "Value associated with a key.",
    "amount": "Target amount or sum to reach.",
    "coins": "List of coin denominations.",
    "candidates": "List of candidate numbers.",
    "prerequisites": "List of prerequisite pairs [course, prereq].",
    "edges": "List of graph edges.",
    "triplets": "List of integer triplets.",
    "hand": "List of card values.",
    "piles": "List of pile sizes.",
    "h": "Hour/time budget or height limit.",
    "gas": "Gas available at each station.",
    "cost": "Travel cost between stations.",
    "tasks": "List of task identifiers.",
    "points": "List of [x, y] coordinate pairs.",
    "word1": "First input word or string.",
    "word2": "Second input word or string.",
    "word3": "Third input string.",
    "text1": "First string for comparison.",
    "text2": "Second string for comparison.",
    "wordDict": "Dictionary of valid words.",
    "wordList": "List of dictionary words.",
    "beginWord": "Starting word for transformation.",
    "endWord": "Target end word.",
    "numCourses": "Total number of courses or nodes.",
    "capacity": "Maximum storage capacity.",
    "timestamp": "Timestamp for time-based operations.",
    "newInterval": "New interval [start, end] to insert.",
    "groupSize": "Required group size.",
    "values": "List of values used to build a structure.",
    "tokens": "List of Reverse Polish Notation tokens.",
    "heights": "List of histogram bar heights.",
    "positions": "List of car positions.",
    "position": "List of car positions on a road.",
    "m": "Number of rows.",
    "lists": "List of linked list heads.",
    "tree": "Root of a binary tree.",
    "subRoot": "Root of the candidate subtree.",
    "preorder": "Preorder traversal of a binary tree.",
    "inorder": "Inorder traversal of a binary tree.",
    "digits": "Phone digit string (2-9).",
    "start": "Start index or backtracking path start.",
    "path": "Current path built during search.",
    "remain": "Remaining value to reach.",
    "lo": "Lower bound of a search range.",
    "hi": "Upper bound of a search range.",
}

RETURN_HINTS: dict[str, str] = {
    "list[int]": "List of integers matching the problem output.",
    "list[list[int]]": "List of integer lists (combinations, intervals, etc.).",
    "list[str]": "List of strings matching the problem output.",
    "list[list[str]]": "List of string lists.",
    "bool": "True if the condition holds; otherwise False.",
    "int": "Integer result for the problem.",
    "float": "Floating-point numeric result.",
    "str": "String result for the problem.",
    "None": "None. The function mutates input in place or performs an action only.",
    "ListNode": "Head node of the resulting linked list.",
    "TreeNode": "Root node of the resulting binary tree.",
    "GraphNode": "Root or cloned node of the graph.",
    "RandomNode": "Head of the deep-copied random-pointer list.",
}

PREAMBLE_DOCSTRINGS: dict[str, str] = {
    "ListNode": "Singly linked list node used by linked-list problems.",
    "TreeNode": "Binary tree node used by tree problems.",
    "GraphNode": "Graph node with a value and neighbor list.",
    "RandomNode": "Linked-list node with an optional random pointer.",
    "_list_to_linked": "Build a linked list from a Python list of values.",
    "_linked_to_list": "Convert a linked list into a Python list of values.",
    "_tree_from_list": "Build a binary tree from a level-order list (None = missing node).",
    "__init__": "Initialize instance attributes.",
}


def _annotation_str(node: ast.expr | None) -> str:
    if node is None:
        return ""
    try:
        return ast.unparse(node)
    except Exception:
        return ""


def _existing_docstring(node: ast.AST) -> str:
    return (ast.get_docstring(node) or "").strip()


def _parse_complexity(doc: str) -> str:
    match = re.search(r"(O\([^)]+\)(?:\s*,\s*O\([^)]+\))?)", doc)
    if match:
        return match.group(1)
    match = re.search(r"O\([^)]+\)[^.]*", doc)
    return match.group(0).strip() if match else ""


def _summary_from_doc(
    doc: str,
    func_name: str,
    problem_title: str,
    class_name: str | None = None,
) -> str:
    if func_name in PREAMBLE_DOCSTRINGS and func_name != "__init__":
        return PREAMBLE_DOCSTRINGS[func_name]
    if func_name == "__init__":
        subject = class_name or problem_title
        return f"Initialize a new `{subject}` instance."
    if doc:
        line = doc.splitlines()[0].strip()
        line = re.sub(r"^Solution\s+\d+:\s*", "", line, flags=re.IGNORECASE)
        line = re.split(r"\s*\(BEST\b", line, maxsplit=1)[0]
        line = line.split("—")[0].split("--")[0].strip(" .")
        if line:
            return line[0].upper() + line[1:] if len(line) > 1 else line.upper()
    readable = func_name.replace("_", " ")
    return f"Solve '{problem_title}' using the {readable} approach."


def _param_description(name: str, annotation: str, problem: dict) -> str:
    sol_docs = problem.get("param_docs") or {}
    if name in sol_docs:
        return sol_docs[name]
    if name in PARAM_HINTS:
        return PARAM_HINTS[name]
    if annotation:
        return f"{name.replace('_', ' ').capitalize()} ({annotation})."
    return f"{name.replace('_', ' ').capitalize()}."


def _return_description(annotation: str, problem: dict) -> str:
    if problem.get("return_doc"):
        return problem["return_doc"]
    if annotation in RETURN_HINTS:
        return RETURN_HINTS[annotation]
    if annotation:
        return f"Value typed as `{annotation}`."
    return "Problem-specific result."


def _build_google_docstring(
    node: ast.FunctionDef | ast.AsyncFunctionDef,
    problem: dict,
    *,
    is_method: bool = False,
    class_name: str | None = None,
) -> str:
    existing = _existing_docstring(node)
    summary = _summary_from_doc(existing, node.name, problem["title"], class_name)
    complexity = _parse_complexity(existing)

    sections: list[str] = [summary, ""]

    if complexity:
        sections.extend([f"Complexity: {complexity}", ""])

    arg_lines: list[str] = []
    for arg in node.args.args:
        if is_method and arg.arg == "self":
            continue
        ann = _annotation_str(arg.annotation)
        arg_lines.append(f"    {arg.arg}: {_param_description(arg.arg, ann, problem)}")

    if arg_lines:
        sections.append("Args:")
        sections.extend(arg_lines)
        sections.append("")

    ret_ann = _annotation_str(node.returns)
    if node.name == "__init__":
        sections.extend(["Returns:", "    None."])
    elif ret_ann and ret_ann != "None":
        sections.extend(["Returns:", f"    {_return_description(ret_ann, problem)}"])

    if class_name and node.name != "__init__":
        sections.extend(["", "Note:", f"    Method of `{class_name}`."])

    return "\n".join(sections).rstrip()


def _build_class_docstring(node: ast.ClassDef, problem: dict) -> str:
    if node.name in PREAMBLE_DOCSTRINGS:
        return PREAMBLE_DOCSTRINGS[node.name]

    existing = _existing_docstring(node)
    summary = _summary_from_doc(existing, node.name, problem["title"])
    # Strip trailing parenthetical fragments from one-line solution docs.
    summary = re.sub(r"\s*\([^)]*\)\s*$", "", summary).strip()
    complexity = _parse_complexity(existing)
    sections = [summary, ""]
    if complexity:
        sections.extend([f"Complexity: {complexity}", ""])
    sections.append("LeetCode design/data-structure implementation.")
    return "\n".join(sections).rstrip()


def _indent_of_line(line: str) -> str:
    return line[: len(line) - len(line.lstrip(" "))]


def _docstring_lines(doc: str, base_indent: str) -> list[str]:
    """Format a Google-style docstring indented inside a class/function body."""
    doc_indent = base_indent + "    "
    inner_lines = textwrap.dedent(doc).strip("\n").splitlines()
    result = [f'{doc_indent}"""']
    for line in inner_lines:
        if line.strip():
            result.append(f"{doc_indent}{line.rstrip()}")
        else:
            result.append("")
    result.append(f'{doc_indent}"""')
    return result


def _collect_targets(tree: ast.Module) -> list[tuple[ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef, str, str | None]]:
    targets: list[tuple[ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef, str, str | None]] = []

    def walk_class(class_node: ast.ClassDef) -> None:
        doc = _build_class_docstring(class_node, problem_context)
        targets.append((class_node, doc, None))
        for item in class_node.body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                fn_doc = _build_google_docstring(item, problem_context, is_method=True, class_name=class_node.name)
                targets.append((item, fn_doc, class_node.name))

    problem_context: dict = {}

    def visit(node: ast.AST, class_name: str | None = None) -> None:
        nonlocal problem_context
        if isinstance(node, ast.ClassDef):
            if class_name is None:
                walk_class(node)
            return
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            fn_doc = _build_google_docstring(node, problem_context, is_method=class_name is not None, class_name=class_name)
            targets.append((node, fn_doc, class_name))

    return targets


def _apply_docstrings(source: str, problem: dict) -> str:
    lines = source.splitlines()
    tree = ast.parse(source)

    edits: list[tuple[int, int, list[str]]] = []

    def process_function(node: ast.FunctionDef | ast.AsyncFunctionDef, class_name: str | None) -> None:
        if node.lineno - 1 >= len(lines):
            return
        indent = _indent_of_line(lines[node.lineno - 1])
        doc = _build_google_docstring(node, problem, is_method=class_name is not None, class_name=class_name)
        new_doc_lines = _docstring_lines(doc, indent)

        if (
            node.body
            and isinstance(node.body[0], ast.Expr)
            and isinstance(node.body[0].value, ast.Constant)
            and isinstance(node.body[0].value.value, str)
        ):
            start = node.body[0].lineno - 1
            end = node.body[0].end_lineno - 1
            edits.append((start, end, new_doc_lines))
        else:
            insert_at = node.lineno  # after def line (0-based insert index)
            edits.append((insert_at, insert_at - 1, new_doc_lines))

    def process_class(node: ast.ClassDef) -> None:
        indent = _indent_of_line(lines[node.lineno - 1])
        if node.name in PREAMBLE_DOCSTRINGS:
            doc = PREAMBLE_DOCSTRINGS[node.name]
        else:
            doc = _build_class_docstring(node, problem)
        new_doc_lines = _docstring_lines(doc, indent)

        if (
            node.body
            and isinstance(node.body[0], ast.Expr)
            and isinstance(node.body[0].value, ast.Constant)
            and isinstance(node.body[0].value.value, str)
        ):
            start = node.body[0].lineno - 1
            end = node.body[0].end_lineno - 1
            edits.append((start, end, new_doc_lines))
        else:
            insert_at = node.lineno
            edits.append((insert_at, insert_at - 1, new_doc_lines))

        for item in node.body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                process_function(item, node.name)

    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            process_class(node)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            process_function(node, None)

    # Apply edits bottom-up so line numbers stay valid.
    for start, end, new_lines in sorted(edits, key=lambda x: x[0], reverse=True):
        if end < start:
            lines[start:start] = new_lines
        else:
            lines[start : end + 1] = new_lines

    return "\n".join(lines) + "\n"


def enhance_code_with_docstrings(code: str, problem: dict) -> str:
    """Replace short docstrings with Google-style documentation."""
    stripped = code.rstrip() + "\n"
    try:
        return _apply_docstrings(stripped, problem)
    except SyntaxError:
        return stripped


def enhance_preamble_with_docstrings(preamble: str, problem: dict) -> str:
    """Add Google-style docstrings to shared helper code in preambles."""
    helper_problem = {
        **problem,
        "title": problem["title"],
        "param_docs": {
            **(problem.get("param_docs") or {}),
            "values": "Sequence of values used to construct the structure.",
            "head": "Head node of a linked list.",
            "val": "Node value for a linked-list or tree node.",
            "next": "Reference to the next linked-list node.",
            "left": "Reference to the left child tree node.",
            "right": "Reference to the right child tree node.",
        },
    }
    return enhance_code_with_docstrings(preamble, helper_problem)
