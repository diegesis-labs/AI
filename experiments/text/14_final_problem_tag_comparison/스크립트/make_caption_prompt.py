"""1단계(태그) 실행 결과로 2단계(캡션) 프롬프트를 완성한다.

  python 스크립트/make_caption_prompt.py --run 결과_API/GEMS9/tags.json --out 결과_API/GEMS9/captions.prompt.txt

키트의 2_캡션_프롬프트_틀.txt를 읽어 {{SCENES}} 자리에 장면마다 id, 감정 태그, 본문을 넣는다.
(run_experiment.py captions는 이 작업을 자동으로 하므로, 프롬프트만 따로 보고 싶을 때 쓴다.)

--no-tags를 붙이면 감정 태그 줄을 빼고 2_캡션_프롬프트_틀_태그없음.txt로 만든다(태그 없는 캡션 실험).
장면 경계와 본문은 태그 결과의 것을 그대로 쓴다.
"""
import argparse, json, os, sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(KIT, "2_캡션_프롬프트_틀.txt")
TEMPLATE_NO_TAGS = os.path.join(KIT, "2_캡션_프롬프트_틀_태그없음.txt")
SENTENCES = os.path.join(KIT, "sentences.jsonl")


def load_run(path):
    raw = open(path, encoding="utf-8").read().strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0]
    return json.loads(raw)


def build(run_path, sentences_path=SENTENCES, template_path=TEMPLATE, include_tags=True):
    sents = [json.loads(l) for l in open(sentences_path, encoding="utf-8") if l.strip()]
    run = load_run(run_path)
    out = []
    for sc in run["scenes"]:
        st, en = sc["start_sentence_idx"], sc["end_sentence_idx"]
        out.append(f"### {sc['id']}")
        if include_tags:
            parts = []
            if sc.get("gems"):
                parts.append("gems=" + ", ".join(sc["gems"]))
            if sc.get("tags"):
                parts.append("tags=" + ", ".join(sc["tags"]))
            out.append("감정 태그: " + "; ".join(parts))
        out.append("본문:")
        out.extend(s["text"] for s in sents[st:en + 1])
        out.append("")
    scenes = "\n".join(out).rstrip()
    tpl = open(template_path, encoding="utf-8").read()
    if "{{SCENES}}" not in tpl:
        sys.exit("틀에 {{SCENES}} 자리가 없습니다.")
    return tpl.replace("{{SCENES}}", scenes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", required=True, help="결과를 쓸 파일(UTF-8)")
    ap.add_argument("--no-tags", action="store_true",
                    help="감정 태그 줄을 빼고 2_캡션_프롬프트_틀_태그없음.txt로 만든다")
    a = ap.parse_args()
    template = TEMPLATE_NO_TAGS if a.no_tags else TEMPLATE
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(build(a.run, template_path=template, include_tags=not a.no_tags) + "\n")
    print("저장:", a.out)


if __name__ == "__main__":
    main()
