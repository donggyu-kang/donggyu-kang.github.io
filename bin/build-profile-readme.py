#!/usr/bin/env python3
"""
_data/profile.yml 을 읽어 GitHub 프로필 README(donggyu-kang/donggyu-kang)를 생성한다.

  python bin/build-profile-readme.py            # 표준 출력
  python bin/build-profile-readme.py out/README.md

이력서(resume.html)와 같은 데이터를 쓰되, 프로필에는 요약본(summary / profile_tech)만 싣는다.
"""
import sys
from pathlib import Path
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "profile.yml"

# skillicons.dev 아이콘 ID → 아이콘 옆에 표시할 이름
ICON_NAMES = {
    "java": "Java", "python": "Python",
    "spring": "Spring Boot", "fastapi": "FastAPI", "gradle": "Gradle",
    "mysql": "MySQL", "postgres": "PostgreSQL",
    "aws": "AWS", "gcp": "GCP", "docker": "Docker",
    "githubactions": "GitHub Actions", "nginx": "Nginx", "linux": "Linux",
    "git": "Git", "idea": "IntelliJ IDEA", "postman": "Postman", "notion": "Notion",
}


def badge(href, label, color, logo):
    """배너 아래에 놓는 shields.io 버튼."""
    text = quote(label.replace("-", "--").replace("_", "__"), safe="")
    return (f'  <a href="{href}"><img src="https://img.shields.io/badge/{text}-{color}'
            f'?style=for-the-badge&logo={logo}&logoColor=white" alt="{label}" /></a>')


def icon(icon_id):
    """아이콘과 이름 한 쌍. 줄이 바뀌어도 이름이 중간에 잘리지 않게 &nbsp; 로 묶는다."""
    name = ICON_NAMES.get(icon_id, icon_id)
    label = name.replace(" ", "&nbsp;")
    return (f'<img src="https://skillicons.dev/icons?i={icon_id}&theme=light" height="24" '
            f'align="center" alt="" />&nbsp;<sub>{label}</sub>')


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
    w(badge(f"{blog}/resume", "Resume", "10B981", "readdotcv"))
    w(badge(blog, "Tech Blog", "0f172a", "github"))
    w(badge(f'mailto:{c["email"]}', c["email"], "0f172a", "gmail"))
    w("</p>")
    w("")
    w("<br>")
    w("")

    # ── Projects (표) ──
    w("## Projects")
    w("")
    # 첫 칸에 nowrap 을 주려고 마크다운 표 대신 HTML 표를 쓴다
    w("<table>")
    w('  <tr><th align="left">프로젝트</th><th align="left">소개</th><th align="left">기술</th></tr>')
    for p in d["projects"]:
        if not p.get("show_on_profile", True):
            continue
        cell = f'<b><a href="{p["url"]}">{p["name"]}</a></b>'
        if p.get("award"):
            # profile_award 의 각 줄이 표 안에서 한 줄씩 표시된다
            lines = p.get("profile_award") or [p["award"].split(" — ")[0]]
            cell += "".join(f"<br><sub>{line}</sub>" for line in lines)
        elif p.get("status") == "wip":
            cell += "<br><sub>진행 중</sub>"
        tech = " ".join(f"<code>{t}</code>" for t in p["profile_tech"])
        w("  <tr>")
        w(f"    <td nowrap>{cell}</td>")
        w(f'    <td>{p["oneline"]}</td>')
        w(f"    <td>{tech}</td>")
        w("  </tr>")
    w("</table>")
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
        icons = " &nbsp;&nbsp; ".join(icon(i) for i in row["icons"])
        w("  <tr>")
        w(f'    <td width="140"><b>{row["label"]}</b></td>')
        w(f"    <td>{icons}</td>")
        w("  </tr>")
    w("</table>")
    w("")
    w("<br>")
    w("")

    # ── Awards & Certifications ──
    w("## Awards & Certifications")
    w("")
    rows = [("수상", a["profile_name"], a["short_org"], a["period"]) for a in d["awards"]]
    rows += [("자격증", ct["name"], ct["org"], ct["period"]) for ct in d["certifications"]]
    w("<table>")
    w('  <tr><th align="left">구분</th><th align="left">내용</th>'
      '<th align="left">기관</th><th align="left">일자</th></tr>')
    for kind, name, org, period in rows:
        w(f"  <tr><td nowrap>{kind}</td><td>{name}</td><td>{org}</td><td nowrap>{period}</td></tr>")
    w("</table>")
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
