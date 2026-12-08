"""태그·캡션 실행 결과를 사람이 읽기 좋은 Markdown으로 저장한다.

  python 스크립트/show_results.py              # 4조건 모두
  python 스크립트/show_results.py GEMS9 FREE   # 고른 조건만

결과_API/{조건}/tags.json(과 있으면 captions.json)을 읽어 결과_API/{조건}/tags.md를 만든다.
captions.json과 captions_notag.json이 모두 있으면, 두 캡션을 장면마다 나란히 놓은
결과_API/{조건}/captions_compare.md도 만든다. captions_ko.json(Claude의 참고용 번역)이 있으면
각 캡션 아래에 (번역)으로 함께 적는다.
결과 파일에 있는 필드를 그대로 옮길 뿐, 새로 계산하거나 판정하지 않는다.
"""
import argparse
import json
import os

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(KIT, "결과_API")
CONDITIONS = ["GEMS9", "GEMS-9-45", "GEMS-MTG", "FREE"]


def load_json(path):
    with open(path, encoding="utf-8") as f:
        raw = f.read().strip()
    if raw.startswith("```"):  # 모델이 코드 펜스를 붙였을 때 벗겨 낸다
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0]
    return json.loads(raw)


def one_line(text):
    return " ".join(str(text).split())


def render(condition, run, captions):
    exp = run.get("experiment", {})
    scenes = run.get("scenes", [])
    lines = [f"# {condition} 결과", ""]
    lines.append("원본: `tags.json`" + (", `captions.json`" if captions else ""))
    lines.append(f"장면 {len(scenes)}개")
    lines.append("")

    criteria = exp.get("scoring_criteria") or {}
    if criteria:
        lines += ["## 채점 기준 (모델이 정함)", ""]
        names = {"sentence_score": "문장 점수", "confidence": "확신도"}
        for key, value in criteria.items():
            lines.append(f"- **{names.get(key, key)}**: {one_line(value)}")
        lines.append("")

    for sc in scenes:
        st, en = sc.get("start_sentence_idx"), sc.get("end_sentence_idx")
        lines += [f"## {sc.get('id')} · 문장 {st}~{en}", ""]
        for field in ("gems", "tags"):
            if sc.get(field):
                lines.append(f"- **{field}**: {', '.join(sc[field])}")
        lines.append(f"- **확신도**: {sc.get('confidence')}")
        lines.append(f"- **확신도 이유**: {one_line(sc.get('confidence_reason', ''))}")
        if sc.get("id") in captions:
            lines.append(f"- **캡션**: {one_line(captions[sc['id']])}")
        lines += ["", "**근거 문장**", ""]
        for n, ev in enumerate(sc.get("evidence_sentences") or [], 1):
            scores = " · ".join(f"{c.get('tag')} {c.get('score')}"
                                for c in ev.get("candidate_scores") or [])
            lines.append(f"{n}. `({ev.get('sentence_idx')})` {one_line(ev.get('text', ''))}")
            lines.append(f"   - 후보 점수: {scores}")
            lines.append(f"   - 최고 태그: {ev.get('top_tag')}")
            lines.append(f"   - 이유: {one_line(ev.get('score_reason', ''))}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def cell(text):
    return one_line(text).replace("|", "\\|")


def with_ko(text, ko):
    if not ko:
        return cell(text)
    return f"{cell(text)}<br><br>(번역) {cell(ko)}"


def render_compare(condition, run, captions, captions_notag, ko):
    scenes = run.get("scenes", [])
    ko_tag = ko.get("captions", {})
    ko_notag = ko.get("captions_notag", {})
    lines = [f"# {condition} 캡션 비교: 태그 있음 / 태그 없음", ""]
    lines.append("원본: `tags.json`, `captions.json`, `captions_notag.json`")
    lines.append(f"장면 {len(scenes)}개. 두 캡션은 장면 경계와 본문이 같고, "
                 "태그 있음 쪽에만 아래 '넘긴 태그'가 프롬프트에 들어갔다.")
    if ko:
        lines.append("")
        lines.append("(번역)은 `captions_ko.json`에서 가져온 Claude의 참고용 번역이다. "
                     "실험 모델의 출력이 아니며 비교·평가에는 영어 원문을 쓴다.")
    lines += ["", "| 장면 | 문장 | 넘긴 태그 | 캡션 (태그 있음) | 캡션 (태그 없음) |",
              "|---|---|---|---|---|"]
    for sc in scenes:
        sid = sc.get("id")
        parts = []
        if sc.get("gems"):
            parts.append("gems=" + ", ".join(sc["gems"]))
        if sc.get("tags"):
            parts.append("tags=" + ", ".join(sc["tags"]))
        lines.append(f"| {sid} | {sc.get('start_sentence_idx')}~{sc.get('end_sentence_idx')} "
                     f"| {cell('; '.join(parts))} "
                     f"| {with_ko(captions.get(sid, '(없음)'), ko_tag.get(sid))} "
                     f"| {with_ko(captions_notag.get(sid, '(없음)'), ko_notag.get(sid))} |")
    return "\n".join(lines) + "\n"


def load_captions(path):
    if not os.path.exists(path):
        return {}
    return {x["id"]: x["caption"] for x in load_json(path).get("captions", [])}


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("conditions", nargs="*", metavar="조건",
                    help="GEMS9, GEMS-9-45, GEMS-MTG, FREE 중 고름 (없으면 4조건 모두)")
    a = ap.parse_args()
    unknown = [c for c in a.conditions if c not in CONDITIONS]
    if unknown:
        ap.error(f"없는 조건: {', '.join(unknown)} (고를 수 있는 조건: {', '.join(CONDITIONS)})")
    for c in a.conditions or CONDITIONS:
        cond_dir = os.path.join(RESULTS, c)
        run_path = os.path.join(cond_dir, "tags.json")
        if not os.path.exists(run_path):
            print(f"[{c}] {run_path}가 없어 건너뜀")
            continue
        run = load_json(run_path)
        captions = load_captions(os.path.join(cond_dir, "captions.json"))
        out = os.path.join(cond_dir, "tags.md")
        write(out, render(c, run, captions))
        print(f"[{c}] 저장: {out}")

        captions_notag = load_captions(os.path.join(cond_dir, "captions_notag.json"))
        if captions and captions_notag:
            ko_path = os.path.join(cond_dir, "captions_ko.json")
            ko = load_json(ko_path) if os.path.exists(ko_path) else {}
            out = os.path.join(cond_dir, "captions_compare.md")
            write(out, render_compare(c, run, captions, captions_notag, ko))
            print(f"[{c}] 저장: {out}")


if __name__ == "__main__":
    main()
