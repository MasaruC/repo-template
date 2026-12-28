"""Helper CLI for managing GitHub Issues and Project v2 boards via `gh`."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from typing import Any

TYPE_LABELS = {
    "bug": "type:bug",
    "feature": "type:feature",
    "task": "type:task",
    "docs": "type:docs",
}

PRIORITY_LABELS = {
    "high": "priority:high",
    "medium": "priority:medium",
    "low": "priority:low",
}

BOARD_COLUMNS = ["Backlog", "Ready", "In Progress", "In Review", "Done"]


def run_gh(args: list[str], *, dry_run: bool = False, check: bool = True) -> subprocess.CompletedProcess[str]:
    """Execute a `gh` CLI command safely without shell interpolation."""
    cmd = ["gh", *args]
    if dry_run:
        print(f"[DRY-RUN] {' '.join(cmd)}")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def get_repo_info() -> dict[str, str]:
    """Resolve the current repository owner and name from `gh`."""
    res = run_gh(["repo", "view", "--json", "nameWithOwner,owner,name"])
    data = json.loads(res.stdout)
    owner = data["owner"]["login"] if isinstance(data.get("owner"), dict) else data.get("owner", "")
    return {
        "owner": owner,
        "name": data.get("name", ""),
        "full_name": data.get("nameWithOwner", ""),
    }


def cmd_labels(args: argparse.Namespace) -> int:
    repo_args = ["--repo", args.repo] if args.repo else []
    res = run_gh(["label", "list", "--limit", "100", "--json", "name,color,description", *repo_args])
    labels: list[dict[str, Any]] = json.loads(res.stdout or "[]")
    if not labels:
        print("No labels found.")
        return 0
    for lbl in sorted(labels, key=lambda x: x["name"]):
        desc = lbl.get("description") or ""
        print(f"- {lbl['name']} (#{lbl['color']}): {desc}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    gh_args = [
        "issue",
        "list",
        "--state",
        args.state,
        "--limit",
        str(args.limit),
        "--json",
        "number,title,state,labels,assignees",
    ]
    if args.repo:
        gh_args.extend(["--repo", args.repo])
    if args.label:
        for lbl in args.label:
            gh_args.extend(["--label", lbl])
    res = run_gh(gh_args)
    issues: list[dict[str, Any]] = json.loads(res.stdout or "[]")
    if not issues:
        print("No matching issues found.")
        return 0
    for issue in issues:
        labels = ", ".join(lbl["name"] for lbl in issue.get("labels", []))
        assignees = ", ".join(a["login"] for a in issue.get("assignees", []))
        meta = []
        if labels:
            meta.append(f"labels=[{labels}]")
        if assignees:
            meta.append(f"assignees=[{assignees}]")
        suffix = f" ({'; '.join(meta)})" if meta else ""
        print(f"#{issue['number']} [{issue['state']}] {issue['title']}{suffix}")
    return 0


def cmd_create(args: argparse.Namespace) -> int:
    labels = [TYPE_LABELS[args.type], PRIORITY_LABELS[args.priority]]
    if args.label:
        labels.extend(args.label)

    gh_args = ["issue", "create", "--title", args.title, "--body", args.body]
    if args.repo:
        gh_args.extend(["--repo", args.repo])
    for lbl in labels:
        gh_args.extend(["--label", lbl])
    if args.assignee:
        for user in args.assignee:
            gh_args.extend(["--assignee", user])

    res = run_gh(gh_args, dry_run=args.dry_run)
    issue_url = res.stdout.strip()
    if not args.dry_run:
        print(issue_url)

    if args.project_number is not None:
        owner = args.owner or (args.repo.split("/")[0] if args.repo and "/" in args.repo else get_repo_info()["owner"])
        target_url = issue_url if issue_url else "https://github.com/OWNER/REPO/issues/<NEW>"
        run_gh(
            [
                "project",
                "item-add",
                str(args.project_number),
                "--owner",
                owner,
                "--url",
                target_url,
            ],
            dry_run=args.dry_run,
        )
    return 0


def cmd_move(args: argparse.Namespace) -> int:
    if args.status not in BOARD_COLUMNS:
        print(f"Warning: '{args.status}' is not in default columns {BOARD_COLUMNS}.", file=sys.stderr)

    owner = args.owner
    repo = args.repo
    if not owner or not repo:
        info = get_repo_info()
        owner = owner or info["owner"]
        repo = repo or info["full_name"]

    if args.dry_run:
        print(
            f"[DRY-RUN] Move issue #{args.issue} in {repo} "
            f"to status '{args.status}' on project #{args.project_number} (owner={owner})"
        )
        return 0

    fields_res = run_gh(
        ["project", "field-list", str(args.project_number), "--owner", owner, "--format", "json"]
    )
    fields_data = json.loads(fields_res.stdout)
    project_res = run_gh(["project", "view", str(args.project_number), "--owner", owner, "--format", "json"])
    project_id = json.loads(project_res.stdout)["id"]

    status_field = next((f for f in fields_data.get("fields", []) if f.get("name") == "Status"), None)
    if not status_field:
        print("Error: Project does not have a 'Status' field.", file=sys.stderr)
        return 1

    option = next((o for o in status_field.get("options", []) if o.get("name") == args.status), None)
    if not option:
        available = [o.get("name") for o in status_field.get("options", [])]
        print(f"Error: Status '{args.status}' not found. Available: {available}", file=sys.stderr)
        return 1

    items_res = run_gh(
        ["project", "item-list", str(args.project_number), "--owner", owner, "--limit", "200", "--format", "json"]
    )
    items = json.loads(items_res.stdout).get("items", [])
    target_item = next(
        (
            item
            for item in items
            if item.get("content", {}).get("number") == args.issue
            and item.get("content", {}).get("repository", "") in ("", repo)
        ),
        None,
    )
    if not target_item:
        print(f"Error: Issue #{args.issue} is not on project #{args.project_number}.", file=sys.stderr)
        return 1

    run_gh(
        [
            "project",
            "item-edit",
            "--id",
            target_item["id"],
            "--project-id",
            project_id,
            "--field-id",
            status_field["id"],
            "--single-select-option-id",
            option["id"],
        ]
    )
    print(f"Moved issue #{args.issue} to '{args.status}'.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="GitHub Issues & Project v2 board helper.")
    parser.add_argument("--repo", help="Target repository in OWNER/NAME format (defaults to current repo).")
    sub = parser.add_subparsers(dest="command", required=True)

    p_labels = sub.add_parser("labels", help="List labels in the repository.")
    p_labels.set_defaults(func=cmd_labels)

    p_list = sub.add_parser("list", help="List issues in the repository.")
    p_list.add_argument("--state", choices=["open", "closed", "all"], default="open")
    p_list.add_argument("--label", action="append", help="Filter by label (repeatable).")
    p_list.add_argument("--limit", type=int, default=30)
    p_list.set_defaults(func=cmd_list)

    p_create = sub.add_parser("create", help="Create a standardized issue.")
    p_create.add_argument("--title", required=True, help="Issue title (prefer Conventional Commits prefix).")
    p_create.add_argument("--body", required=True, help="Issue markdown body.")
    p_create.add_argument("--type", choices=sorted(TYPE_LABELS), required=True)
    p_create.add_argument("--priority", choices=sorted(PRIORITY_LABELS), default="medium")
    p_create.add_argument("--label", action="append", help="Extra label (repeatable).")
    p_create.add_argument("--assignee", action="append", help="GitHub username to assign (repeatable).")
    p_create.add_argument("--project-number", type=int, help="Optional Project v2 number to add the issue to.")
    p_create.add_argument("--owner", help="Project owner login (defaults to repo owner).")
    p_create.add_argument("--dry-run", action="store_true", help="Print commands without executing.")
    p_create.set_defaults(func=cmd_create)

    p_move = sub.add_parser("move", help="Move an issue to a status column on Project v2.")
    p_move.add_argument("--project-number", type=int, required=True)
    p_move.add_argument("--issue", type=int, required=True)
    p_move.add_argument("--status", required=True, help=f"Target status column ({', '.join(BOARD_COLUMNS)}).")
    p_move.add_argument("--owner", help="Project owner login (defaults to repo owner).")
    p_move.add_argument("--dry-run", action="store_true", help="Print action without executing.")
    p_move.set_defaults(func=cmd_move)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except subprocess.CalledProcessError as exc:
        if exc.stderr:
            print(exc.stderr.strip(), file=sys.stderr)
        return exc.returncode or 1


if __name__ == "__main__":
    raise SystemExit(main())
