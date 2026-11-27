#!/usr/bin/env python3
"""
_data/profile.yml 을 읽어 GitHub 프로필 README(donggyu-kang/donggyu-kang)를 생성한다.

  python bin/build-profile-readme.py            # 표준 출력
  python bin/build-profile-readme.py out/README.md

이력서(resume.html)와 같은 데이터를 쓰되, 프로필에는 요약본(summary / profile_tech)만 싣는다.
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "profile.yml"


def render(d):
    c = d["contacts"]
    blog = c["blog"].rstrip("/")
    out = []
    w = out.append

    # ── 헤더 배너 (assets/header.svg 는 프로필 레포에서 직접 관리) ──
    w(f'<a href="{c["github"]}"><img src="./assets/header.svg" width="100%" '
      f'alt="{d["name_en"]} — {d["role"]}" /></a>')
    w("")
    w('<p align="center">')
    w(f'  <a href="{blog}/resume">Resume</a> &nbsp;·&nbsp;')
    w(f'  <a href="{blog}">Tech Blog</a> &nbsp;·&nbsp;')
    w(f'  <a href="mailto:{c["email"]}">{c["email"]}</a>')
    w("</p>")
    w("")
    w("<br>")
    w("")

    # ── About ──
    w("## About Me")
    w("")
    w(d["about"]["profile_lead"])
    w(d["about"]["profile_sub"])
    w("")
    if d["about"].get("profile_recent"):
        w(f'> **Recent** &nbsp; {d["about"]["profile_recent"]}')
        w("")
    for h in d["highlights"]:
        w(f'- **{h["title"]}** — {h["body"]}')
    w("")
    w("<br>")
    w("")

    # ── Tech Stack (skillicons.dev 아이콘) ──
    w("## Tech Stack")
    w("")
    w("<table>")
    for row in d["skills"]:
        if not row.get("icons"):
            continue
        icons = ",".join(row["icons"])
        w("  <tr>")
        w(f'    <td width="140"><b>{row["label"]}</b></td>')
        w(f'    <td><img src="https://skillicons.dev/icons?i={icons}&theme=light" height="40" alt="{icons}" /></td>')
        w("  </tr>")
    w("</table>")
    w("")
    w("<br>")
    w("")

    # ── Projects (표) ──
    w("## Projects")
    w("")
    w("| 프로젝트 | 소개 | 기술 |")
    w("|:--|:--|:--|")
    for p in d["projects"]:
        cell = f'**[{p["name"]}]({p["url"]})**'
        if p.get("award"):
            cell += f'<br><sub>{p["award"].split(" — ")[0]}</sub>'
        elif p.get("status") == "wip":
            cell += "<br><sub>진행 중</sub>"
        tech = " ".join(f"`{t}`" for t in p["profile_tech"])
        w(f'| {cell} | {p["oneline"]} | {tech} |')
    w("")
    w("<br>")
    w("")

    # ── Awards & Certifications ──
    w("## Awards & Certifications")
    w("")
    w("| 구분 | 내용 | 기관 | 일자 |")
    w("|:--|:--|:--|:--|")
    for a in d["awards"]:
        w(f'| 수상 | {a["profile_name"]} | {a["short_org"]} | {a["period"]} |')
    for ct in d["certifications"]:
        w(f'| 자격증 | {ct["name"]} | {ct["org"]} | {ct["period"]} |')
    w("")
    w("<!-- 이 파일은 donggyu-kang.github.io/_data/profile.yml 에서 자동 생성됩니다. 직접 수정하지 마세요. -->")

    return "\n".join(out) + "\n"


def main():
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    text = render(data)
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path} ({len(text)} bytes)")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
