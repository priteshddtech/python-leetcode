"""
Generate LeetCode problem files grouped by category.
Run from repo root: python leetcode/_build/generate.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

from docstrings import enhance_code_with_docstrings, enhance_preamble_with_docstrings  # noqa: E402
from problems import ALL_PROBLEMS  # noqa: E402

CATEGORY_PREAMBLES = {
    "linked-list": '''class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def _list_to_linked(values: list[int]) -> ListNode:
    dummy = ListNode(0)
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def _linked_to_list(head: ListNode) -> list[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out
''',
    "trees": '''class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def _tree_from_list(values: list) -> TreeNode:
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root
''',
}


def render_file(problem: dict) -> str:
    """Render a single problem .py file."""
    question_lines = problem["question"].strip().splitlines()
    question_block = "\n".join(f"    {line}" if line.strip() else "" for line in question_lines)
    header = f'''"""
LeetCode #{problem["number"]} - {problem["title"]}
Difficulty: {problem["difficulty"]}
Category: {problem["category_label"]}
URL: https://leetcode.com/problems/{problem["url_slug"]}/

QUESTION:
{question_block}
"""'''

    parts = [header, ""]
    preamble = CATEGORY_PREAMBLES.get(problem["category"], "")
    if preamble:
        parts.append(enhance_preamble_with_docstrings(preamble.rstrip(), problem).rstrip())
        parts.append("")

    best_name = problem["best"]
    alias = problem.get("alias", best_name)

    for sol in problem["solutions"]:
        enhanced = enhance_code_with_docstrings(sol["code"].rstrip(), problem)
        parts.append(enhanced.rstrip())
        parts.append("")

    parts.append(f"\n# Best solution alias — used when this file is run directly")
    parts.append(f"{alias} = {best_name}\n")

    parts.append('if __name__ == "__main__":')
    parts.append(f'    print("Running BEST solution: {best_name}\\n")')
    parts.append("    " + problem["test_runner"].strip().replace("\n", "\n    "))
    parts.append("")

    return "\n".join(parts)


def main() -> None:
    created = 0
    skipped = 0
    for prob in ALL_PROBLEMS:
        category_dir = ROOT / prob["category"]
        category_dir.mkdir(parents=True, exist_ok=True)
        out_path = category_dir / f'{prob["slug"]}.py'
        content = render_file(prob)
        if out_path.exists() and prob.get("skip_if_exists"):
            skipped += 1
            continue
        out_path.write_text(content, encoding="utf-8")
        created += 1

    # Remove old flat two-sum if it exists outside category folder
    old_flat = ROOT / "two-sum-problem.py"
    if old_flat.exists():
        old_flat.unlink()

    print(f"Generated {created} files ({skipped} skipped).")
    print(f"Categories: {len(set(p['category'] for p in ALL_PROBLEMS))}")
    print(f"Total problems: {len(ALL_PROBLEMS)}")


if __name__ == "__main__":
    main()
