"""OpenAI API로 태그 4조건과 캡션 4조건을 실행하고 결과를 저장한다.

사용법 (키트 폴더에서):
  python 스크립트/run_experiment.py tags
  python 스크립트/run_experiment.py captions
  python 스크립트/run_experiment.py captions_notag   # 감정 태그 없이 본문만 넘긴 캡션(추가 실험)

- API 키는 환경 변수 OPENAI_API_KEY로만 넣는다(파일에 적지 않는다).
- 조건마다 독립된 요청 1번씩 보낸다. 이미 결과가 있는 조건은 건너뛴다(--overwrite로 다시 실행).
- 결과는 결과_API/{조건}/ 폴더에 저장한다.
    tags.json, tags.meta.json                          태그 결과와 호출 기록
    captions.json, captions.meta.json, captions.prompt.txt   캡션 결과, 호출 기록, 보낸 프롬프트
    captions_notag.json, captions_notag.meta.json, captions_notag.prompt.txt   태그 없는 캡션
- 응답이 끊겼거나(status가 completed가 아님) JSON이 깨졌으면 {이름}.failed.json으로 따로 저장한다.
  이 파일은 결과로 쓰지 않으며, 다음 실행에서 그 조건을 다시 호출한다.
"""
import argparse, json, os, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
CONDITIONS = ["GEMS9", "GEMS-9-45", "GEMS-MTG", "FREE"]
PRICE_IN, PRICE_OUT = 0.10, 0.50  # gpt-6-luna 표준 요금(달러/100만 토큰), 비용 추정용


def strip_fence(t):
    t = t.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1] if "\n" in t else ""
        if t.rstrip().endswith("```"):
            t = t.rstrip()[:-3]
    return t.strip()


def meta_path(path):
    base, ext = os.path.splitext(path)
    return f"{base}.meta{ext}"


def failed_path(path):
    base, ext = os.path.splitext(path)
    return f"{base}.failed{ext}"


def call(client, model, effort, prompt):
    r = client.responses.create(model=model, reasoning={"effort": effort}, input=prompt)
    usage = r.usage.model_dump() if getattr(r, "usage", None) else None
    meta = {
        "model": getattr(r, "model", model),
        "effort": effort,
        "response_id": r.id,
        "status": getattr(r, "status", None),
        "incomplete_details": r.incomplete_details.model_dump() if getattr(r, "incomplete_details", None) else None,
        "usage": usage,
        "called_at": datetime.now(timezone.utc).isoformat(),
    }
    return r.output_text, meta


def caption_prompt(run_path, include_tags=True):
    sys.path.insert(0, HERE)
    from make_caption_prompt import build  # noqa
    template = "2_캡션_프롬프트_틀.txt" if include_tags else "2_캡션_프롬프트_틀_태그없음.txt"
    return build(run_path, os.path.join(KIT, "sentences.jsonl"), os.path.join(KIT, template),
                 include_tags=include_tags)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["tags", "captions", "captions_notag"])
    ap.add_argument("--conditions", nargs="+", default=CONDITIONS, choices=CONDITIONS)
    ap.add_argument("--model", default="gpt-6-luna")
    ap.add_argument("--effort", default="medium", choices=["none", "low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        sys.exit("OPENAI_API_KEY가 없습니다. 터미널에서 $env:OPENAI_API_KEY=\"sk-...\" 를 먼저 입력하세요.")
    from openai import OpenAI
    client = OpenAI(timeout=1800)

    total_in = total_out = 0

    for c in a.conditions:
        out_dir = os.path.join(KIT, "결과_API", c)
        os.makedirs(out_dir, exist_ok=True)
        if a.stage == "tags":
            out = os.path.join(out_dir, "tags.json")
            prompt = open(os.path.join(KIT, "1_태그_프롬프트", f"{c}.txt"), encoding="utf-8").read()
        else:
            run = os.path.join(out_dir, "tags.json")
            if not os.path.exists(run):
                print(f"[{c}] 태그 결과({run})가 없어 건너뜀")
                continue
            if a.stage == "captions":
                out = os.path.join(out_dir, "captions.json")
                prompt = caption_prompt(run)
            else:  # captions_notag: 같은 장면·본문에서 감정 태그 줄만 뺀다
                out = os.path.join(out_dir, "captions_notag.json")
                prompt = caption_prompt(run, include_tags=False)
            prompt_copy = os.path.splitext(out)[0] + ".prompt.txt"
            with open(prompt_copy, "w", encoding="utf-8") as f:
                f.write(prompt)

        if os.path.exists(out) and not a.overwrite:
            print(f"[{c}] 이미 있음 → 건너뜀 ({out}). 다시 하려면 --overwrite")
            continue

        print(f"[{c}] {a.stage} 실행 중... (몇 분 걸릴 수 있음)")
        text, meta = call(client, a.model, a.effort, prompt)
        meta.update({"condition": c, "stage": a.stage})
        body = strip_fence(text)

        try:
            json.loads(body)
            json_ok = True
            ok = "JSON 정상"
        except ValueError as e:
            json_ok = False
            ok = f"JSON 읽기 실패: {e}"

        # 끊긴 응답(status가 completed가 아님)이나 JSON이 깨진 응답은 결과 이름으로 저장하지 않는다.
        # 그래야 다음 실행에서 "이미 있음"으로 건너뛰지 않고, 다른 단계가 잘못된 결과를 읽지 않는다.
        failed = meta["status"] != "completed" or not json_ok
        save = failed_path(out) if failed else out
        with open(save, "w", encoding="utf-8") as f:
            f.write(body + "\n")
        with open(meta_path(save), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)

        u = meta["usage"] or {}
        ti, to = u.get("input_tokens", 0) or 0, u.get("output_tokens", 0) or 0
        total_in += ti
        total_out += to
        print(f"[{c}] 저장: {save} / {ok} / 상태 {meta['status']} / 입력 {ti} 출력 {to} 토큰")
        if failed:
            print(f"[{c}] ⚠ 실패한 응답이라 결과로 쓰지 않습니다. 이 조건을 다시 실행하세요.")

    cost = total_in / 1e6 * PRICE_IN + total_out / 1e6 * PRICE_OUT
    print(f"이번 실행 예상 비용(표준 요금 기준): 약 ${cost:.4f}")


if __name__ == "__main__":
    main()
