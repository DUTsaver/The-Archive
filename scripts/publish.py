#!/usr/bin/env python3
"""
The Archive — 本地发布工具
==========================

在本地检查文章、重新生成 posts.json、并准备提交信息，方便用 GitHub Desktop 推送。

用法：
    python3 scripts/publish.py            # 检查并重新生成 posts.json（只看不改提交）
    python3 scripts/publish.py --commit   # 生成 posts.json 并自动 git add + commit

说明：
    · 本工具只负责“本地生成 + 可选本地提交”，推送仍由你（通过 GitHub Desktop）
      来完成，因为本机命令行访问 GitHub 需要授权。
    · 运行前请先用 GitHub Desktop “Fetch origin” 拉取最新的远程内容，避免冲突。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVES = ROOT / "Archives"
OUTPUT = ROOT / "posts.json"

COMMIT_MSG_PREFIX = "Update article index"


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=check)


def git_status() -> str:
    return run(["git", "status", "--porcelain"]).stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="The Archive 本地发布工具")
    parser.add_argument(
        "--commit",
        action="store_true",
        help="重新生成 posts.json 并自动 git add + commit（不推送）",
    )
    parser.add_argument(
        "--skip-check",
        action="store_true",
        help="跳过未提交改动检查（一般不需要）",
    )
    args = parser.parse_args()

    # ---- 1) 可选：检查工作区是否有未提交的改动 ----
    if args.commit and not args.skip_check:
        status = git_status()
        if status:
            print("[WARN] 检测到未提交的改动：")
            print("      " + status.replace("\n", "\n      "))
            print("      为避免把无关改动卷进提交，请先处理后再运行。")
            return 1

    # ---- 2) 调用官方生成脚本（复用 GitHub Actions 里的逻辑） ----
    print("[1/3] 重新生成 posts.json ...")
    gen = run(
        [sys.executable, str(ROOT / "scripts" / "generate_posts.py")],
        check=False,
    )
    print(gen.stdout, end="")
    if gen.returncode != 0:
        print("[ERROR] generate_posts.py 运行失败：", file=sys.stderr)
        print(gen.stderr, file=sys.stderr)
        return gen.returncode

    if not args.commit:
        print("\n[OK] posts.json 已更新。如需提交，请使用 --commit 或手动 git add + commit。")
        return 0

    # ---- 3) 提交 posts.json ----
    print("[2/3] git add posts.json ...")
    run(["git", "add", str(OUTPUT)])

    diff = run(["git", "diff", "--cached", "--quiet"], check=False)
    if diff.returncode == 0:
        print("[SKIP] posts.json 没有变化，无需提交。")
        return 0

    print(f"[3/3] 提交：{COMMIT_MSG_PREFIX} ...")
    commit = run(
        ["git", "commit", "-m", COMMIT_MSG_PREFIX],
        check=False,
    )
    print(commit.stdout, end="")
    if commit.returncode != 0:
        print(commit.stderr, file=sys.stderr)
        return commit.returncode

    print("\n[OK] 已提交。请用 GitHub Desktop 推送（Push origin）。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
