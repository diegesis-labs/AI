"""모델 실행 결과(JSON 1개)를 AI_CONTRACT 책 묶음 형식으로 바꾸고 검증한다.

사용 예
  # 1) 캡션·임베딩 없이: 실험 결과만 규격 형태로 정리하고 검사 (zip은 만들지 않음)
  python 스크립트/build_book_bundle.py --run 결과_API/GEMS-MTG/tags.json --sentences sentences.jsonl \
      --out 결과_API/GEMS-MTG/bundle_GEMS-MTG --condition GEMS-MTG --model-name "gpt-..."

  # 2) 캡션과 임베딩까지 준비됐을 때: 완전한 책 묶음 zip 생성
  python 스크립트/build_book_bundle.py ... --captions 결과_API/GEMS-MTG/captions.json \
      --embeddings 결과_API/GEMS-MTG/scene_embeddings.muq-mulan.parquet --zip

입력 파일
  --run         프롬프트의 출력 JSON ({"experiment": {...}, "scenes": [...]})
  --sentences   sentences.jsonl (idx, is_paragraph_start, text)
  --captions    (선택) 2단계 캡션 프롬프트의 출력 JSON 그대로({"captions": [...]}) 또는
                한 줄에 {"id": "scene_0001", "caption": "..."}인 JSONL — 묶음의 caption이 됨
  --embeddings  (선택) id, embedding 두 열의 parquet — 캡션을 임베딩 모델로 바꾼 결과

출력 (--out 폴더)
  manifest.json, sentences.jsonl, scenes.jsonl, (있으면) scene_embeddings.<모델>.parquet,
  validation_report.txt, (--zip이고 오류가 없으면) <폴더 이름>.zip

규격에 없는 실험용 필드(confidence, confidence_reason, evidence_sentences)는 scenes.jsonl에 그대로 둔다.
백엔드는 이런 필드를 무시하고 적재 응답에 "무시한 필드"로 알려 준다(AI_CONTRACT 2절).
"""
import argparse, json, math, os, sys, zipfile
from datetime import datetime, timezone

GEMS_VALUES = ["wonder", "transcendence", "tenderness", "nostalgia", "peacefulness",
               "power", "joyful_activation", "tension", "sadness"]
GEMS45 = {
    "wonder": ["happy", "filled with wonder", "allured", "dazzled", "moved", "admiring"],
    "transcendence": ["inspired", "feeling of transcendence", "feeling of spirituality", "thrills", "fascinated", "overwhelmed"],
    "tenderness": ["in love", "sensual", "affectionate", "tender", "mellowed"],
    "nostalgia": ["sentimental", "dreamy", "nostalgic", "melancholic"],
    "peacefulness": ["calm", "relaxed", "serene", "soothed", "meditative"],
    "power": ["energetic", "triumphant", "fiery", "strong", "heroic"],
    "joyful_activation": ["stimulated", "joyful", "animated", "feel like dancing", "amused"],
    "tension": ["agitated", "nervous", "tense", "impatient", "irritated"],
    "sadness": ["sad", "sorrowful", "tearful"],
}
GEMS_MTG = {
    "peacefulness": ["calm", "relaxing", "meditative", "soft", "mellow"],
    "tenderness": ["love", "romantic", "soft"],
    "nostalgia": ["melancholic"],
    "wonder": ["dream", "space", "deep"],
    "transcendence": ["epic", "inspiring", "uplifting", "emotional"],
    "joyful_activation": ["happy", "fun", "funny", "upbeat", "positive", "party", "hopeful"],
    "power": ["energetic", "powerful", "action", "adventure", "motivational", "epic"],
    "sadness": ["sad", "melancholic"],
    "tension": ["dramatic", "horror", "dark", "heavy"],
}
CONDITIONS = ["GEMS9", "GEMS-9-45", "GEMS-MTG", "FREE"]
K = 5


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def load_run(path):
    raw = open(path, encoding="utf-8").read().strip()
    if raw.startswith("```"):  # 모델이 코드 펜스를 붙였을 때 벗겨 낸다
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0]
    return json.loads(raw)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--sentences", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--condition", required=True, choices=CONDITIONS)
    ap.add_argument("--model-name", default=None, help="실험에 쓴 LLM 이름(기록용)")
    ap.add_argument("--book-id", default="the-final-problem-ko")
    ap.add_argument("--title", default="마지막 사건")
    ap.add_argument("--author", default="아서 코넌 도일")
    ap.add_argument("--chapter-title", default="마지막 사건")
    ap.add_argument("--captions", default=None, help="2단계 캡션 결과 → caption")
    ap.add_argument("--embeddings", default=None)
    ap.add_argument("--embedding-model", default="muq-mulan")
    ap.add_argument("--embedding-dim", type=int, default=512)
    ap.add_argument("--zip", action="store_true")
    a = ap.parse_args()

    errors, warnings = [], []   # errors = 규격(백엔드 검증) 위반, warnings = 실험 규칙 위반
    sentences = read_jsonl(a.sentences)
    run = load_run(a.run)
    scenes = run.get("scenes", [])
    exp = run.get("experiment", {})
    n = len(sentences)
    last_idx = n - 1

    # --- sentences.jsonl (4.2절)
    for i, s in enumerate(sentences):
        if s.get("idx") != i:
            errors.append(f"sentences: idx가 0부터 빠짐없이 이어지지 않음 (위치 {i}, 값 {s.get('idx')})"); break
        if not isinstance(s.get("is_paragraph_start"), bool) or not isinstance(s.get("text"), str):
            errors.append(f"sentences[{i}]: is_paragraph_start(bool) 또는 text(str) 누락")

    # --- captions (2단계 출력 JSON {"captions": [...]} 또는 한 줄에 {"id","caption"}인 JSONL)
    def load_captions(path):
        raw = open(path, encoding="utf-8").read().strip()
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
        if raw.startswith("{") and '"captions"' in raw[:200]:
            items = json.loads(raw)["captions"]
        else:
            items = [json.loads(l) for l in raw.splitlines() if l.strip()]
        return {c["id"]: c for c in items}

    captions = load_captions(a.captions) if a.captions else {}
    for cid in captions:
        if cid not in {s.get("id") for s in scenes}:
            warnings.append(f"captions: 없는 장면 {cid}의 캡션")

    # --- scenes.jsonl (4.3절) + 실험 규칙
    if not scenes:
        errors.append("scenes: 장면이 하나 이상 있어야 함")
    seen_ids = set()
    out_scenes = []
    prev_end = -1
    for k, sc in enumerate(scenes):
        sid = sc.get("id")
        where = f"scenes[{k}]({sid})"
        if not isinstance(sid, str) or not sid:
            errors.append(f"{where}: id 누락")
        elif sid in seen_ids:
            errors.append(f"{where}: id 중복")
        seen_ids.add(sid)
        st, en = sc.get("start_sentence_idx"), sc.get("end_sentence_idx")
        if not (isinstance(st, int) and isinstance(en, int)):
            errors.append(f"{where}: start/end_sentence_idx는 정수여야 함"); continue
        if not (0 <= st <= en <= last_idx):
            errors.append(f"{where}: 범위 {st}~{en}이 문장 인덱스 0~{last_idx}를 벗어나거나 거꾸로임")
        if st <= prev_end:
            errors.append(f"{where}: 앞 장면과 겹침 (앞 장면 끝 {prev_end}, 이 장면 시작 {st})")
        if st > prev_end + 1:
            warnings.append(f"{where}: 앞 장면과 사이가 빔 ({prev_end + 1}~{st - 1}) — 실험 규칙은 모든 문장 포함")
        prev_end = max(prev_end, en)

        # 라벨 (2절)
        tags, gems = sc.get("tags"), sc.get("gems")
        if tags is not None:
            if not (isinstance(tags, list) and tags and all(isinstance(t, str) and t for t in tags)):
                errors.append(f"{where}: tags는 비어 있지 않은 문자열 목록이어야 함")
        if gems is not None:
            if not (isinstance(gems, list) and gems):
                errors.append(f"{where}: gems는 하나 이상인 목록이어야 함")
            else:
                bad = [g for g in gems if g not in GEMS_VALUES]
                if bad: errors.append(f"{where}: gems에 허용되지 않은 값 {bad}")
                if len(set(gems)) != len(gems): errors.append(f"{where}: gems에 같은 값이 두 번 있음")
        for f in ("valence", "arousal"):
            v = sc.get(f)
            if v is not None and not (isinstance(v, (int, float)) and -1 <= v <= 1):
                errors.append(f"{where}: {f}는 -1~1 실수여야 함")

        mt = sc.get("mentioned_tracks")
        if not isinstance(mt, list):
            errors.append(f"{where}: mentioned_tracks 목록이 없음")
            mt = []
        for t in mt:
            if not (isinstance(t, dict) and isinstance(t.get("title"), str) and t["title"].strip()):
                errors.append(f"{where}: mentioned_tracks 항목에 비어 있지 않은 title이 없음")

        # 실험 규칙: 대표 태그 1개, 조건별 어휘
        if not (isinstance(tags, list) and len(tags) == 1):
            warnings.append(f"{where}: tags는 대표 태그 1개여야 함")
        if a.condition == "FREE":
            if gems is not None: warnings.append(f"{where}: FREE 조건은 gems를 쓰지 않음")
        else:
            if not (isinstance(gems, list) and len(gems) == 1):
                warnings.append(f"{where}: gems는 대표 차원 1개여야 함")
            elif isinstance(tags, list) and tags:
                g, t = gems[0], tags[0]
                if a.condition == "GEMS9" and t != g:
                    warnings.append(f"{where}: GEMS9는 tags와 gems가 같은 값이어야 함")
                if a.condition == "GEMS-9-45" and t not in GEMS45.get(g, []):
                    warnings.append(f"{where}: '{t}'는 {g}의 감정어가 아님")
                if a.condition == "GEMS-MTG" and t not in GEMS_MTG.get(g, []):
                    warnings.append(f"{where}: '{t}'는 {g}의 무드 태그가 아님")
        conf = sc.get("confidence")
        if not (isinstance(conf, int) and 0 <= conf <= 100):
            warnings.append(f"{where}: confidence는 0~100 정수여야 함")
        ev = sc.get("evidence_sentences", [])
        length = en - st + 1
        if len(ev) != min(K, length):
            warnings.append(f"{where}: 근거 문장 {len(ev)}개 (기대 {min(K, length)}개)")
        for e in ev:
            ei = e.get("sentence_idx")
            if not (isinstance(ei, int) and st <= ei <= en):
                warnings.append(f"{where}: 근거 문장 {ei}가 장면 밖")
            elif e.get("text", "").strip() != sentences[ei]["text"].strip():
                warnings.append(f"{where}: 근거 문장 {ei}의 text가 원문과 다름")
            cs = e.get("candidate_scores", [])
            total = sum(c.get("score", 0) for c in cs)
            if total != 100:
                warnings.append(f"{where}: 근거 문장 {ei}의 후보 점수 합 {total} (100이어야 함)")
            if a.condition != "FREE":
                bad = [c.get("tag") for c in cs if c.get("tag") not in GEMS_VALUES]
                if bad: warnings.append(f"{where}: 근거 문장 {ei}의 후보 태그가 9개 차원이 아님 {bad}")

        # 캡션 (필수)
        out = dict(sc)
        c = captions.get(sid, {})
        cap = c.get("caption") if captions else sc.get("caption")
        if cap:
            out["caption"] = cap
        else:
            errors.append(f"{where}: caption 없음 (별도 캡션 단계 결과를 --captions로 넣어야 함)")
        out_scenes.append(out)

    if scenes and prev_end != last_idx:
        warnings.append(f"마지막 장면이 마지막 문장({last_idx})에서 끝나지 않음 (끝: {prev_end})")

    # --- 임베딩 (2절, 4.4절)
    emb_file = None
    if a.embeddings:
        import pyarrow.parquet as pq
        tbl = pq.read_table(a.embeddings).to_pydict()
        ids, vecs = tbl.get("id", []), tbl.get("embedding", [])
        emb = dict(zip(ids, vecs))
        if len(emb) != len(ids): errors.append("embeddings: id 중복")
        for sid in seen_ids:
            if sid not in emb: errors.append(f"embeddings: 장면 {sid}의 벡터가 없음")
        for sid, v in emb.items():
            if sid not in seen_ids: errors.append(f"embeddings: 없는 장면 {sid}을 가리킴")
            if len(v) != a.embedding_dim: errors.append(f"embeddings: {sid} 차원 {len(v)} ≠ {a.embedding_dim}")
            norm = math.sqrt(sum(x * x for x in v))
            if abs(norm - 1) > 1e-3: errors.append(f"embeddings: {sid} L2 정규화 안 됨 (길이 {norm:.4f})")
        emb_file = f"scene_embeddings.{a.embedding_model}.parquet"
    else:
        errors.append("embeddings 없음 (캡션을 임베딩한 parquet을 --embeddings로 넣어야 함)")

    # --- 쓰기
    os.makedirs(a.out, exist_ok=True)
    manifest = {
        "bundle_type": "book",
        "schema_version_no": 1,
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "book": {
            "id": a.book_id, "title": a.title, "author": a.author, "language": "ko",
            "chapters": [{"chapter_no": 1, "title": a.chapter_title, "first_sentence_idx": 0}],
        },
        "embedding_models": [{"name": a.embedding_model, "dim": a.embedding_dim}],
        "files": {"sentences": "sentences.jsonl", "scenes": "scenes.jsonl",
                  "embeddings": {a.embedding_model: emb_file or f"scene_embeddings.{a.embedding_model}.parquet"}},
        # 규격에 없는 필드 — 백엔드는 무시함. 실험 기록용.
        "experiment": {"condition": a.condition, "llm": a.model_name,
                       "scoring_criteria": exp.get("scoring_criteria")},
    }
    with open(os.path.join(a.out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    with open(os.path.join(a.out, "sentences.jsonl"), "w", encoding="utf-8") as f:
        for s in sentences: f.write(json.dumps(s, ensure_ascii=False) + "\n")
    with open(os.path.join(a.out, "scenes.jsonl"), "w", encoding="utf-8") as f:
        for s in out_scenes: f.write(json.dumps(s, ensure_ascii=False) + "\n")
    if a.embeddings:
        import shutil
        shutil.copyfile(a.embeddings, os.path.join(a.out, emb_file))

    report = [f"condition={a.condition} scenes={len(scenes)} sentences={n}",
              f"규격 오류 {len(errors)}개 (있으면 백엔드 적재 실패)"] + [f"  - {e}" for e in errors] + \
             [f"실험 규칙 경고 {len(warnings)}개"] + [f"  - {w}" for w in warnings]
    with open(os.path.join(a.out, "validation_report.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
    print("\n".join(report))

    if a.zip:
        if errors:
            print("규격 오류가 있어 zip을 만들지 않았습니다."); sys.exit(1)
        zpath = os.path.join(a.out, os.path.basename(os.path.normpath(a.out)) + ".zip")
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for name in ["manifest.json", "sentences.jsonl", "scenes.jsonl", emb_file]:
                z.write(os.path.join(a.out, name), arcname=name)  # 파일은 zip 최상위
        print("zip:", zpath)


if __name__ == "__main__":
    main()
