# FREE 결과

원본: `FREE.json`, `FREE.captions.json`
장면 17개

## 채점 기준 (모델이 정함)

- **문장 점수**: 문장 자체의 정서 표현과 사건 맥락이 후보 감정을 얼마나 직접적이고 강하게 뒷받침하는지를 기준으로 백분율을 배분한다. 가장 잘 뒷받침되는 감정이 top_tag이며 후보 점수의 합은 100이다.
- **확신도**: 장면 안의 주요 문장과 사건 흐름이 대표 태그를 얼마나 일관되고 직접적으로 뒷받침하는지를 기준으로 0~100의 정수로 매긴다. 정서가 뚜렷하고 다른 감정으로 해석될 여지가 적을수록 높게, 정서가 혼합되거나 변화가 클수록 낮게 매긴다.

## scene_0001 · 문장 0~11

- **tags**: somber
- **확신도**: 94
- **확신도 이유**: 글을 쓰는 화자의 무거운 마음과 친구를 잃은 빈자리가 반복해서 드러나며, 서술 전체가 애도의 정서로 분명하게 시작된다.
- **캡션**: Somber Victorian cinematic instrumental with a restrained piano, warm low strings, and a mournful solo cello. Slow, reflective pacing and a sense of friendship, loss, and a final testimony.

**근거 문장**

1. `(0)` 무거운 마음으로 펜을 든다.
   - 후보 점수: somber 85 · sadness 15
   - 최고 태그: somber
   - 이유: ‘무거운 마음’이 글을 쓰는 행위의 정서를 직접 규정한다. 슬픔도 담겼지만, 애도와 침잠이 함께 느껴져 somber가 가장 가깝다.
2. `(1)` 내 친구 셜록 홈즈 씨를 남다른 사람으로 만들었던 그 비범한 재능을 기록하는 것도 이 글이 마지막이 될 것이다.
   - 후보 점수: somber 65 · sadness 25 · nostalgia 10
   - 최고 태그: somber
   - 이유: ‘마지막’이라는 표현이 상실을 예고하며 회고의 분위기를 만든다. 친구를 기리는 애도의 정서가 향수보다 강하다.
3. `(5)` 두 해가 흘렀어도 좀처럼 메워지지 않는 빈자리를 내 삶에 남긴 그 사건에 대해서는 아무 말도 하지 않으려 했다.
   - 후보 점수: grief 55 · somber 35 · reluctance 10
   - 최고 태그: grief
   - 이유: ‘좀처럼 메워지지 않는 빈자리’가 지속되는 상실의 감정을 직접 드러낸다. 침울한 분위기도 강하지만 문장 자체의 핵심은 애도다.
4. `(6)` 그러나 최근 제임스 모리아티 대령이 형의 명예를 옹호하며 발표한 편지들 때문에 나는 어쩔 수 없이 다시 펜을 들게 되었고, 일어난 일을 있는 그대로 세상에 밝히는 수밖에 없게 되었다.
   - 후보 점수: resolve 45 · somber 35 · unease 20
   - 최고 태그: resolve
   - 이유: 원치 않던 글쓰기를 다시 시작하게 된 상황에서 진실을 밝히겠다는 결심이 나타난다. 다만 앞선 애도의 흐름이 문장에 무게를 더한다.
5. `(11)` 모리아티 교수와 셜록 홈즈 씨 사이에 실제로 어떤 일이 있었는지 처음으로 밝히는 것은 내가 해야 할 일이다.
   - 후보 점수: resolve 55 · somber 30 · duty 15
   - 최고 태그: resolve
   - 이유: ‘내가 해야 할 일’이라는 표현이 진실을 밝히려는 단호한 의지를 보인다. 그러나 그 의무의 배경에는 앞서 제시된 애도의 분위기가 남아 있다.

## scene_0002 · 문장 12~21

- **tags**: uneasy
- **확신도**: 81
- **확신도 이유**: 두 사람의 관계가 멀어진 회고에서 홈즈의 갑작스러운 방문과 쫓기는 듯한 말로 정서가 불안하게 기운다. 위협의 구체적 원인은 아직 밝혀지지 않아 확신도는 다소 낮춘다.
- **캡션**: Uneasy, understated mystery score with muted strings, sparse piano notes, and a faint ticking pulse. Quietly tense and intimate, building as an unexpected visitor arrives.

**근거 문장**

1. `(12)` 기억하는 분들도 있겠지만, 내가 결혼한 뒤 개업의로 일하기 시작하면서 홈즈와 나 사이의 아주 가까웠던 관계는 어느 정도 달라졌다.
   - 후보 점수: wistful 45 · uneasy 35 · neutral 20
   - 최고 태그: wistful
   - 이유: 가까웠던 관계가 달라졌다는 회고에는 희미한 아쉬움이 있다. 다만 이 장면은 곧 닥칠 불안을 향해 전환된다.
2. `(17)` 그러니 4월 24일 저녁, 그가 내 진료실로 걸어 들어오는 것을 보고 나는 꽤 놀랐다.
   - 후보 점수: surprise 55 · uneasy 35 · curiosity 10
   - 최고 태그: surprise
   - 이유: 예상하지 못한 방문에 대한 놀라움이 직접 표현된다. 놀라움은 뒤이어 드러날 불길한 사정과 이어져 불안의 기색도 띤다.
3. `(18)` 그는 평소보다 훨씬 더 창백하고 야위어 보였다.
   - 후보 점수: concern 50 · uneasy 40 · sadness 10
   - 최고 태그: concern
   - 이유: 평소와 다른 창백하고 야윈 모습이 건강과 안전에 대한 걱정을 불러온다. 장면의 불안한 기운을 뒷받침하는 관찰이다.
4. `(20)` “최근에 좀 쫓기는 처지였거든.
   - 후보 점수: uneasy 65 · fear 25 · tension 10
   - 최고 태그: uneasy
   - 이유: ‘쫓기는 처지’라는 말이 위협을 암시하며 불안을 직접 뒷받침한다. 구체적인 위험의 정도는 아직 밝혀지지 않는다.
5. `(21)` 덧문을 닫아도 괜찮겠나?”
   - 후보 점수: caution 50 · uneasy 40 · fear 10
   - 최고 태그: caution
   - 이유: 주변을 차단하려는 요청은 조심스러운 경계심을 드러낸다. 장면 전체의 불안과 맞닿지만 이 문장만으로 공포가 확정되지는 않는다.

## scene_0003 · 문장 22~53

- **tags**: suspense
- **확신도**: 95
- **확신도 이유**: 덧문을 잠그고 공기총을 두려워한다고 밝히며, 피 묻은 손까지 보여 주는 일련의 행동이 임박한 위험과 긴장을 선명하게 만든다.
- **캡션**: Suspenseful chamber-orchestral music with a low string ostinato, restrained heartbeat-like percussion, and delicate high notes. Dark, watchful, and tightly controlled, as danger closes in.

**근거 문장**

1. `(22)` 방 안의 불빛이라고는 내가 책을 읽던 탁자 위의 램프뿐이었다.
   - 후보 점수: suspense 50 · uneasy 35 · calm 15
   - 최고 태그: suspense
   - 이유: 희미한 램프 하나뿐인 실내 묘사가 고립되고 불길한 분위기를 조성한다. 위험이 아직 드러나지 않아 정서의 강도는 행동 묘사보다 낮다.
2. `(23)` 홈즈는 벽을 따라 조심스레 돌아가더니 덧문을 탁 닫고 빗장을 단단히 질렀다.
   - 후보 점수: suspense 60 · fear 25 · caution 15
   - 최고 태그: suspense
   - 이유: 조심스럽게 움직여 창을 잠그는 행동은 외부의 위협을 예상하게 한다. 공포보다는 위험이 다가오는 긴장감이 중심이다.
3. `(27)` “공기총이.”
   - 후보 점수: fear 45 · suspense 45 · alarm 10
   - 최고 태그: fear
   - 이유: 공기총을 두려워한다고 명시해 공포가 직접 드러난다. 짧고 불완전한 답변이 위험의 정체에 대한 긴장도 함께 키운다.
4. `(30)` 하지만 위험이 코앞에 닥쳤는데도 그것을 인정하지 않는 건 용기가 아니라 어리석음이지.
   - 후보 점수: danger 45 · caution 35 · suspense 20
   - 최고 태그: danger
   - 이유: 위험이 바로 앞에 닥쳤다고 명확히 말한다. 위험을 인정해야 한다는 경계의 태도도 강하게 나타난다.
5. `(38)` 램프 불빛 아래로 그의 손가락 관절 두 군데가 터져서 피가 흐르는 것이 보였다.
   - 후보 점수: alarm 45 · suspense 40 · violence 15
   - 최고 태그: alarm
   - 이유: 피가 흐르는 상처는 실제 몸싸움이 있었음을 보여 주어 경계심을 급격히 높인다. 장면의 핵심인 위험한 상황을 구체화한다.

## scene_0004 · 문장 54~80

- **tags**: ominous
- **확신도**: 91
- **확신도 이유**: 런던에 숨어 있는 범죄의 배후가 소개되고 그 인물이 악마적이고 위험한 기질을 지녔다고 묘사된다. 정체가 서서히 밝혀지는 불길함이 일관된다.
- **캡션**: Ominous Victorian detective-score instrumental led by shadowy low strings, bassoon, and measured piano. Slow, intellectual, and increasingly sinister, evoking a hidden criminal mastermind.

**근거 문장**

1. `(56)` “그래, 바로 그게 이 일의 천재성이자 놀라운 점일세!” 그가 외쳤다.
   - 후보 점수: surprise 40 · ominous 35 · admiration 25
   - 최고 태그: surprise
   - 이유: 홈즈는 모리아티의 정체가 알려지지 않았다는 점을 놀라운 일로 강조한다. 그 놀라움은 범죄자의 은밀함에 대한 불길한 인식과 이어진다.
2. `(57)` “그자는 런던 구석구석에 스며 있는데, 그 이름을 들어 본 사람은 아무도 없네.
   - 후보 점수: ominous 60 · fear 25 · mystery 15
   - 최고 태그: ominous
   - 이유: 도시 전역에 스며들었지만 아무도 정체를 모른다는 설명이 잠복한 위협을 만든다. 비밀스러운 범죄자의 존재가 불길하다.
3. `(60)` 내가 그자를 쓰러뜨릴 수만 있다면, 이 사회를 그자에게서 해방할 수만 있다면, 나는 내 경력이 정점에 이르렀다고 여기고 좀 더 평온한 삶으로 돌아설 각오가 되어 있네.
   - 후보 점수: resolve 45 · hope 30 · ominous 25
   - 최고 태그: resolve
   - 이유: 범죄자를 쓰러뜨려 사회를 해방하겠다는 강한 결의가 드러난다. 동시에 그 목표가 아직 이뤄지지 않았다는 위협의 배경도 남아 있다.
4. `(69)` 하지만 그자에게는 더없이 악마적인 기질이 대물림되어 있었네.
   - 후보 점수: evil 60 · ominous 35 · disgust 5
   - 최고 태그: evil
   - 이유: ‘악마적인 기질’이라는 표현이 인물의 악함을 직접 규정한다. 그 묘사는 장면 전체의 불길한 정서를 강화한다.
5. `(80)` 그러다 마침내 실마리를 붙잡을 때가 왔지.
   - 후보 점수: anticipation 45 · hope 30 · ominous 25
   - 최고 태그: anticipation
   - 이유: 오래 찾던 실마리를 붙잡았다는 말은 다음 전개를 기대하게 한다. 그러나 그 실마리가 위험한 범죄자에게 이어져 불길한 분위기도 유지된다.

## scene_0005 · 문장 81~112

- **tags**: menace
- **확신도**: 94
- **확신도 이유**: 모리아티가 범죄 조직의 중심에서 모든 일을 조종하며 법의 손길을 피한다는 설명이 반복된다. 규모와 통제력이 구체적으로 제시되어 위협의 성격이 분명하다.
- **캡션**: Menacing orchestral thriller music with brooding cellos, deep bass, and a steady, tightening rhythm. Conveys a vast criminal network closing its trap, with restrained but growing menace.

**근거 문장**

1. `(81)` “그자는 범죄계의 나폴레옹일세, 왓슨.
   - 후보 점수: menace 50 · power 35 · admiration 15
   - 최고 태그: menace
   - 이유: 범죄계의 지배자로 비유되며 거대한 위협이 암시된다. 그 권력에 대한 경탄도 일부 섞여 있다.
2. `(85)` “그는 거미줄 한가운데 앉은 거미처럼 꼼짝도 하지 않네.
   - 후보 점수: menace 55 · ominous 35 · calm 10
   - 최고 태그: menace
   - 이유: 거미줄의 중심에 앉아 조직을 지배하는 이미지가 위협적인 통제력을 드러낸다. 겉으로 움직이지 않는다는 점도 불길하다.
3. `(92)` 그러면 교수에게 말이 전해지고, 일이 계획되어 실행되네.
   - 후보 점수: menace 50 · tension 30 · coldness 20
   - 최고 태그: menace
   - 이유: 범죄가 조직적으로 계획되고 실행되는 구조를 설명한다. 감정적 폭발보다 체계적인 위협이 강조된다.
4. `(100)` 내가 무슨 수를 써도 법정에서 유죄를 끌어낼 증거를 얻기란 불가능해 보였지.
   - 후보 점수: frustration 45 · menace 40 · despair 15
   - 최고 태그: frustration
   - 이유: 범죄자의 안전장치 때문에 법적 증거를 얻지 못하는 난관이 좌절을 낳는다. 이는 조직의 위협적인 영향력을 보여 주는 근거이기도 하다.
5. `(111)` 이어서 세기의 형사 재판이 열리고, 마흔 건이 넘는 미해결 사건이 풀리고, 그들은 모두 교수형을 받게 될 걸세.
   - 후보 점수: anticipation 45 · justice 35 · menace 20
   - 최고 태그: anticipation
   - 이유: 대규모 체포와 재판이 임박했다는 전망이 기대를 만든다. 장면의 주된 위협을 설명하는 중에 반격의 가능성도 나타난다.

## scene_0006 · 문장 113~122

- **tags**: rivalry
- **확신도**: 93
- **확신도 이유**: 두 인물이 서로의 수를 읽으며 맞서는 대결이 묘사되고, 모리아티가 직접 홈즈 앞에 나타나 대치가 현실화된다.
- **캡션**: Tense, cerebral instrumental duel between two evenly matched minds, driven by agile strings, clipped piano figures, and a persistent low pulse. Elegant, restless, and sharply competitive.

**근거 문장**

1. `(115)` 내가 그를 옭아매려고 내딛는 걸음을 하나도 빠짐없이 지켜보고 있었지.
   - 후보 점수: rivalry 50 · tension 35 · fear 15
   - 최고 태그: rivalry
   - 이유: 모리아티가 홈즈의 수사를 계속 감시하며 맞서 왔다는 설명이다. 양측의 대결 구도가 긴장을 만든다.
2. `(117)` 분명히 말하지만, 친구, 그 소리 없는 대결을 자세히 기록할 수만 있다면 탐정의 역사에서 가장 눈부신 공방전으로 남을 걸세.
   - 후보 점수: rivalry 55 · tension 30 · admiration 15
   - 최고 태그: rivalry
   - 이유: ‘대결’과 ‘공방전’이라는 말이 두 인물 사이의 맞섬을 직접 가리킨다. 그 수준에 대한 홈즈의 감탄도 함께 담긴다.
3. `(119)` 그가 깊숙이 찔러 들어오면, 나는 간발의 차로 한 수 앞서 받아쳤지.
   - 후보 점수: rivalry 55 · tension 35 · triumph 10
   - 최고 태그: rivalry
   - 이유: 서로 공격하고 받아치는 수 싸움이 명확하게 묘사된다. ‘간발의 차’가 대결의 긴박함을 더한다.
4. `(120)` 오늘 아침 마지막 조치를 끝냈네.
   - 후보 점수: anticipation 45 · resolve 35 · rivalry 20
   - 최고 태그: anticipation
   - 이유: 마지막 조치가 끝났다는 말이 대결의 결말을 앞둔 기대를 만든다. 행동을 마무리한 결의도 드러난다.
5. `(122)` 그런데 내가 방에 앉아 그 일을 곰곰이 생각하고 있을 때, 문이 열리더니 모리아티 교수가 내 앞에 서 있었네.
   - 후보 점수: shock 40 · tension 35 · rivalry 25
   - 최고 태그: shock
   - 이유: 예상치 못한 순간에 적수가 직접 나타나는 장면이 충격과 긴장을 일으킨다. 두 사람의 대결이 눈앞의 대치로 바뀐다.

## scene_0007 · 문장 123~188

- **tags**: threat
- **확신도**: 97
- **확신도 이유**: 모리아티의 방문부터 총을 둔 대치, 협박과 파멸의 경고까지 위협이 직접적이고 지속적으로 고조된다.
- **캡션**: Threatening chamber-orchestral score with dissonant low strings, sparse brass, and an unnerving slow pulse. Quietly confrontational and dangerous, building around a poised face-to-face standoff.

**근거 문장**

1. `(124)` 하지만 그토록 내 머릿속을 차지하고 있던 바로 그 사람이 우리 집 문간에 서 있는 것을 보았을 때는 솔직히 흠칫 놀랐네.
   - 후보 점수: shock 45 · fear 30 · tension 25
   - 최고 태그: shock
   - 이유: 오랫동안 의식하던 적수가 갑자기 눈앞에 나타나 흠칫 놀랐다고 밝힌다. 그 놀라움에는 즉각적인 위협에 대한 두려움이 있다.
2. `(132)` “사실 그가 들어오는 순간 나는 내가 극도로 위험한 처지에 놓였다는 것을 곧바로 알아차렸네.
   - 후보 점수: fear 50 · threat 40 · alertness 10
   - 최고 태그: fear
   - 이유: 위험한 처지임을 즉시 알아차렸다는 설명이 두려움을 뒷받침한다. 위험은 추상적이지 않고 바로 앞에 있다.
3. `(136)` 그는 여전히 웃으며 눈을 깜박였지만, 그의 눈빛에는 총을 거기 두길 정말 잘했다는 생각이 들게 하는 무언가가 있었네.
   - 후보 점수: suspicion 45 · threat 35 · unease 20
   - 최고 태그: suspicion
   - 이유: 웃음과 달리 눈빛이 총의 필요성을 느끼게 한다. 겉모습과 내면의 위험이 어긋나 의심과 불안이 커진다.
4. `(167)` ‘피할 수 없는 파멸이지.
   - 후보 점수: threat 55 · fear 35 · despair 10
   - 최고 태그: threat
   - 이유: 모리아티가 피할 수 없는 파멸을 예고하며 노골적으로 위협한다. 장면의 직접적인 적대감이 가장 잘 드러난다.
5. `(181)` ‘당신은 나를 이기고 싶겠지만, 당신은 결코 나를 이기지 못할 거요.
   - 후보 점수: threat 50 · defiance 35 · rivalry 15
   - 최고 태그: threat
   - 이유: 승리를 부정하며 상대를 제압하겠다는 위협이 드러난다. 대결의 도전적 성격도 담겨 있다.

## scene_0008 · 문장 189~213

- **tags**: danger
- **확신도**: 96
- **확신도 이유**: 협박이 실제 공격으로 이어져 마차와 낙하물, 곤봉 든 습격자가 차례로 등장한다. 반복되는 생명의 위협이 장면의 정서를 지배한다.
- **캡션**: Urgent suspense music with agitated strings, low percussion, and sudden sharp accents. A tense Victorian chase atmosphere, suggesting repeated attacks and narrowly escaped danger.

**근거 문장**

1. `(190)` 솔직히 그 일은 내 마음에 불쾌한 여운을 남겼네.
   - 후보 점수: uneasy 45 · discomfort 35 · fear 20
   - 최고 태그: uneasy
   - 이유: 면담 뒤에도 불쾌한 여운이 남았다는 말이 지속되는 불안을 보여 준다. 곧 실제 공격을 설명하며 이 기색이 구체화된다.
2. `(199)` 벤팅크 가에서 웰벡 가 교차로로 이어지는 모퉁이를 지날 때, 말 두 마리가 끄는 짐마차 한 대가 맹렬한 속도로 모퉁이를 돌아 번개처럼 내게 달려들었지.
   - 후보 점수: danger 60 · fear 25 · shock 15
   - 최고 태그: danger
   - 이유: 짐마차가 맹렬한 속도로 달려들어 목숨을 위협하는 상황이 직접 묘사된다. 위험 자체가 문장의 중심이다.
3. `(203)` 그런데 비어 가를 걸어 내려가는데 어느 집 지붕에서 벽돌 한 장이 떨어져 내 발치에서 산산조각이 났네.
   - 후보 점수: danger 55 · alarm 30 · suspicion 15
   - 최고 태그: danger
   - 이유: 머리 위에서 벽돌이 떨어져 발치에서 깨지는 사건은 신체적 위험을 선명하게 보여 준다. 의도된 공격인지에 대한 의심도 이어진다.
4. `(208)` 그리고 지금 자네에게 오는 길에 곤봉을 든 불한당에게 습격을 당했지.
   - 후보 점수: danger 55 · violence 35 · fear 10
   - 최고 태그: danger
   - 이유: 곤봉을 든 자에게 직접 습격당했다는 물리적 위협이 명백하다. 폭력의 묘사가 장면의 위험을 뒷받침한다.
5. `(212)` 나는 그동안 친구의 용기에 감탄한 적이 많았지만, 이때만큼 감탄한 적은 없었다.
   - 후보 점수: admiration 65 · concern 20 · danger 15
   - 최고 태그: admiration
   - 이유: 화자가 홈즈의 용기에 감탄한다고 직접 말한다. 다만 그 용기가 드러난 배경에는 끔찍한 공격과 위험이 있다.

## scene_0009 · 문장 214~249

- **tags**: urgent
- **확신도**: 91
- **확신도 이유**: 위험을 피하고 체포가 이뤄질 때까지 몸을 숨기려는 계획이 구체적인 지시와 빠른 출발로 이어진다. 서두르는 상황과 긴박한 준비가 뚜렷하다.
- **캡션**: Urgent, stealthy orchestral instrumental with quick muted strings, ticking percussion, and a rising pulse. Conveys a carefully timed escape plan and the pressure of being pursued.

**근거 문장**

1. `(216)` 자네에게 나는 위험한 손님이 될 수도 있어.
   - 후보 점수: concern 40 · danger 35 · urgency 25
   - 최고 태그: concern
   - 이유: 홈즈는 자신이 왓슨을 위험에 빠뜨릴 수 있다고 걱정한다. 위험을 피하기 위한 움직임의 필요성이 암시된다.
2. `(220)` 그러니 경찰이 움직일 수 있게 될 때까지 남은 며칠 동안 몸을 피하는 게 상책이라는 건 분명하네.
   - 후보 점수: urgency 50 · caution 35 · fear 15
   - 최고 태그: urgency
   - 이유: 경찰이 움직일 때까지 즉시 몸을 피해야 한다는 필요가 분명하게 제시된다. 조심스러운 판단이 행동의 긴급성을 뒷받침한다.
3. `(230)` 자네는 이제 나와 한편이 되어 유럽에서 가장 영리한 악당과 가장 강력한 범죄 조직을 상대로 2인조 승부를 벌이는 셈이니까.
   - 후보 점수: tension 45 · determination 35 · danger 20
   - 최고 태그: tension
   - 이유: 강력한 범죄 조직과 맞서는 상황이 대결의 긴장을 만든다. 왓슨과 함께 행동하겠다는 결의도 드러난다.
4. `(247)` 홈즈는 자기가 머무는 집에 화를 불러올지도 모른다고 생각했고, 그래서 서둘러 떠나려 한다는 것이 분명했다.
   - 후보 점수: urgency 45 · concern 35 · fear 20
   - 최고 태그: urgency
   - 이유: 주변 사람에게 위험이 번질 수 있어 서둘러 떠난다는 점이 긴급한 행동을 설명한다. 타인을 향한 걱정도 담겨 있다.
5. `(248)` 그는 다음 날 계획에 대해 몇 마디 급히 일러 주고는 일어나 나와 함께 정원으로 나가 모티머 가로 이어지는 담을 넘었다.
   - 후보 점수: urgency 55 · suspense 30 · caution 15
   - 최고 태그: urgency
   - 이유: 계획을 급히 알리고 담을 넘어 떠나는 행동이 상황의 서두름을 직접 보여 준다. 들키지 않으려는 긴장도 배어 있다.

## scene_0010 · 문장 250~308

- **tags**: suspense
- **확신도**: 93
- **확신도 이유**: 출발 준비가 잘 진행되다가 홈즈가 나타나지 않아 불안이 커지고, 변장한 홈즈의 등장과 모리아티의 추격, 하숙방 방화 소식으로 긴장이 이어진다.
- **캡션**: Suspenseful cinematic music with a quick, pulsing string pattern, light ticking percussion, and sudden bursts of motion. Builds from anxious waiting to a daring escape and near capture.

**근거 문장**

1. `(258)` 이제 걱정거리는 홈즈가 나타나지 않는다는 것뿐이었다.
   - 후보 점수: worry 50 · suspense 40 · fear 10
   - 최고 태그: worry
   - 이유: 약속한 홈즈가 오지 않아 걱정이 시작된다. 그가 나타날지 알 수 없는 기다림이 서스펜스를 만든다.
2. `(268)` 그가 오지 않는 것은 밤사이 무슨 변을 당했기 때문이 아닐까 하는 생각이 들자 오싹한 두려움이 밀려왔다.
   - 후보 점수: fear 55 · suspense 35 · dread 10
   - 최고 태그: fear
   - 이유: 홈즈에게 불행이 닥쳤을 가능성을 떠올리며 ‘오싹한 두려움’이 밀려온다고 직접 말한다. 기다림의 긴장도 함께 강해진다.
3. `(275)` 한순간 주름이 펴지고, 턱에 닿을 듯하던 코가 제자리로 물러나고, 튀어나왔던 아랫입술이 들어가며 우물거리던 입이 멈추고, 흐릿하던 눈에 다시 불꽃이 돌아오고, 구부정하던 몸이 쭉 펴졌다.
   - 후보 점수: surprise 55 · relief 25 · suspense 20
   - 최고 태그: surprise
   - 이유: 노쇠한 신부가 홈즈로 변하는 과정이 연속적으로 드러나 큰 놀라움을 일으킨다. 기다리던 사람이 나타난 안도감도 일부 있다.
4. `(280)` “그자들이 우리 뒤를 바짝 쫓고 있다고 생각할 만한 이유가 있거든.
   - 후보 점수: suspense 50 · danger 35 · fear 15
   - 최고 태그: suspense
   - 이유: 적이 바짝 추격하고 있다는 말이 앞으로의 위험을 예고한다. 추격이 실제로 얼마나 가까운지 알 수 없어 긴장감이 유지된다.
5. `(292)` “어젯밤 그자들이 우리 하숙방에 불을 질렀네.
   - 후보 점수: shock 40 · danger 35 · anger 25
   - 최고 태그: shock
   - 이유: 하숙방 방화 소식은 적의 공격이 실제로 이어졌음을 알려 충격을 준다. 안전한 거처도 위협받았다는 위험과 분노가 뒤따른다.

## scene_0011 · 문장 309~346

- **tags**: cat_and_mouse
- **확신도**: 95
- **확신도 이유**: 모리아티가 홈즈의 예상대로 움직일 것이라는 추론을 중심으로, 열차와 경로를 이용한 추격과 회피가 이어진다. 서로의 판단을 읽는 쫓고 쫓기는 구도가 명확하다.
- **캡션**: Clever cat-and-mouse chase score with nimble strings, brisk piano, and a lightly driving rhythm. Playful in its tactical turns but edged with danger as pursuers close in.

**근거 문장**

1. `(310)` “이보게 왓슨, 그자가 지적으로 나와 완전히 같은 수준이라고 했을 때 자네는 그 뜻을 제대로 알아듣지 못한 모양이군.
   - 후보 점수: rivalry 45 · suspense 35 · warning 20
   - 최고 태그: rivalry
   - 이유: 모리아티를 자신과 대등한 적수라고 다시 강조한다. 그 능력이 추격을 위협적으로 만들 것이라는 경고도 담긴다.
2. `(316)` “특별 열차를 전세 내겠지.”
   - 후보 점수: anticipation 45 · suspense 35 · confidence 20
   - 최고 태그: anticipation
   - 이유: 모리아티가 취할 법한 다음 수를 예측해 추격의 전개를 앞당긴다. 예측이 맞을지에 대한 긴장도 있다.
3. `(320)` 그자는 거기서 우리를 따라잡을 걸세.
   - 후보 점수: suspense 50 · danger 35 · dread 15
   - 최고 태그: suspense
   - 이유: 추격자가 따라잡을 것이라는 전망이 임박한 위험과 긴장을 만든다. 결과가 아직 확정되지 않아 suspense가 중심이다.
4. `(330)` “그다음엔 시골길을 가로질러 뉴헤이븐까지 가서, 거기서 디에프로 건너가야지.
   - 후보 점수: determination 40 · urgency 35 · suspense 25
   - 최고 태그: determination
   - 이유: 추격을 피하기 위한 구체적인 우회 경로를 단호하게 결정한다. 계획의 신속함과 위험 회피가 함께 나타난다.
5. `(338)` 1분 뒤, 객차 한 량을 단 기관차가 역으로 이어지는 탁 트인 곡선 선로를 따라 질주해 오는 것이 보였다.
   - 후보 점수: suspense 55 · danger 30 · alarm 15
   - 최고 태그: suspense
   - 이유: 추격용 기관차가 질주해 오는 모습이 추격을 현실화하고 긴장을 높인다. 두 사람은 몸을 숨길 만큼 위험에 가까이 있다.

## scene_0012 · 문장 347~366

- **tags**: disappointment
- **확신도**: 93
- **확신도 이유**: 도주가 이어지는 동안 경찰의 답신은 모리아티의 탈출을 알리고, 홈즈는 계획이 무너진 좌절과 왓슨을 걱정하는 태도를 보인다.
- **캡션**: Disappointed, subdued orchestral instrumental with soft piano and weary cello over restrained strings. A quiet sense of defeat and separation, carrying onward with a thread of loyal resolve.

**근거 문장**

1. `(349)` 홈즈는 전보를 찢어 열어 보더니 쓰라린 욕설을 내뱉으며 벽난로 속에 내던졌다.
   - 후보 점수: anger 45 · disappointment 40 · frustration 15
   - 최고 태그: anger
   - 이유: 답신을 찢어 던지고 욕설을 내뱉는 행동에서 분노가 드러난다. 계획이 실패했음을 확인한 실망과 좌절이 그 원인이다.
2. `(351)` “그자가 빠져나갔네!”
   - 후보 점수: disappointment 55 · shock 25 · frustration 20
   - 최고 태그: disappointment
   - 이유: 모리아티가 체포를 피했다는 사실을 짧게 선언해 계획 실패의 실망을 드러낸다. 뜻밖의 결과에 대한 충격도 있다.
3. `(354)` 그자는 경찰을 따돌렸네.
   - 후보 점수: disappointment 45 · frustration 35 · fear 20
   - 최고 태그: disappointment
   - 이유: 모리아티가 경찰을 따돌려 체포를 피했다는 결과가 좌절을 낳는다. 그가 여전히 자유롭다는 점은 뒤이은 위험을 예고한다.
4. `(357)` 왓슨, 자네는 영국으로 돌아가는 게 좋겠네.
   - 후보 점수: concern 50 · sadness 25 · disappointment 25
   - 최고 태그: concern
   - 이유: 홈즈는 왓슨을 위험에서 떼어 놓으려 한다. 실패 뒤에도 친구의 안전을 걱정하는 마음이 드러난다.
5. `(362)` 내가 그자의 성격을 제대로 읽었다면, 그자는 내게 복수하는 데 온 힘을 쏟을 걸세.
   - 후보 점수: dread 45 · danger 35 · concern 20
   - 최고 태그: dread
   - 이유: 모리아티가 복수에 집중할 것이라는 예측이 닥쳐올 위협에 대한 불길한 예감을 만든다. 왓슨을 걱정하는 맥락도 남아 있다.

## scene_0013 · 문장 367~386

- **tags**: uneasy_beauty
- **확신도**: 88
- **확신도 이유**: 아름다운 알프스 여행의 묘사와 홈즈를 둘러싼 지속적인 경계가 함께 놓인다. 풍경은 평온하지만 그 평온이 완전히 안전하지 않아 복합 정서로 판단한다.
- **캡션**: Uneasy yet beautiful alpine instrumental with delicate piano, flowing strings, and airy woodwinds. Evokes spring green valleys beneath snowy peaks, with a subtle undertone of pursuit and watchfulness.

**근거 문장**

1. `(368)` 아래로는 봄의 연초록, 위로는 겨울의 순백이 펼쳐진 아름다운 여행이었다.
   - 후보 점수: beauty 65 · peace 25 · unease 10
   - 최고 태그: beauty
   - 이유: 봄과 겨울의 풍경을 아름답다고 직접 묘사한다. 다만 주변의 경계심 때문에 완전한 평온으로만 읽히지는 않는다.
2. `(369)` 하지만 홈즈가 자신에게 드리운 그림자를 단 한순간도 잊지 않고 있다는 것은 분명했다.
   - 후보 점수: unease 60 · dread 30 · beauty 10
   - 최고 태그: unease
   - 이유: ‘드리운 그림자’를 잊지 못한다는 표현이 위협을 의식하는 불안을 나타낸다. 앞선 아름다운 풍경과 대조된다.
3. `(373)` 오른쪽 산등성이에서 떨어져 나온 커다란 바위 하나가 요란하게 굴러 내려와 우리 뒤의 호수로 굉음을 내며 떨어졌다.
   - 후보 점수: alarm 45 · danger 35 · unease 20
   - 최고 태그: alarm
   - 이유: 큰 바위가 요란한 소리를 내며 떨어져 순간적인 경보와 위험을 일으킨다. 자연 현상인지 공격인지 모호해 불안도 남는다.
4. `(377)` 다만 예상했던 일이 그대로 일어나는 것을 보는 사람 같은 표정으로 나를 보며 미소 지었다.
   - 후보 점수: unease 55 · suspicion 30 · calm 15
   - 최고 태그: unease
   - 이유: 낙석을 예상된 일처럼 받아들이는 홈즈의 표정은 추적의 위험이 계속되고 있음을 암시한다. 미소가 있어도 안도감보다 불안이 앞선다.
5. `(380)` 그는 사회가 모리아티 교수에게서 해방된다는 보장만 있다면 기꺼이 자신의 경력을 끝내겠다는 말을 몇 번이고 되풀이했다.
   - 후보 점수: resolve 45 · sacrifice 35 · unease 20
   - 최고 태그: resolve
   - 이유: 자신의 경력을 끝내더라도 사회를 모리아티에게서 해방하겠다는 의지가 드러난다. 반복되는 말에는 위협이 아직 끝나지 않았다는 불안도 배어 있다.

## scene_0014 · 문장 387~415

- **tags**: foreboding
- **확신도**: 94
- **확신도 이유**: 폭포의 압도적이고 위협적인 풍경이 자세히 묘사되고, 편지로 인해 왓슨이 홈즈를 떠나는 상황과 마지막 모습이 이어져 불길한 예감이 강해진다.
- **캡션**: Foreboding, atmospheric orchestral music with deep sustained strings, distant rumbling percussion, and cold, spacious textures. Slow and monumental, suggesting a treacherous mountain waterfall and an approaching tragedy.

**근거 문장**

1. `(395)` 그곳은 정말로 무시무시한 곳이었다.
   - 후보 점수: foreboding 55 · fear 35 · awe 10
   - 최고 태그: foreboding
   - 이유: 장소를 ‘무시무시한 곳’이라고 직접 규정해 불길한 인상을 만든다. 폭포의 웅장함에 대한 경외도 일부 섞일 수 있다.
2. `(396)` 눈 녹은 물로 불어난 급류가 엄청난 심연으로 곤두박질치고, 그 심연에서는 불타는 집에서 피어오르는 연기처럼 물보라가 뭉게뭉게 솟구쳤다.
   - 후보 점수: awe 40 · foreboding 40 · fear 20
   - 최고 태그: awe
   - 이유: 거대한 급류와 솟구치는 물보라가 압도적인 자연의 규모를 드러낸다. 불타는 집과 심연의 비유가 불길한 예감을 더한다.
3. `(400)` 끝없이 굉음을 내며 쏟아져 내리는 기다란 초록 물줄기와, 끝없이 쉭쉭거리며 솟구치는 두껍게 일렁이는 물보라의 장막이 쉴 새 없이 소용돌이치고 울부짖어 사람을 어지럽게 했다.
   - 후보 점수: overwhelming 45 · foreboding 40 · fear 15
   - 최고 태그: overwhelming
   - 이유: 쉴 새 없이 소용돌이치고 울부짖는 폭포가 감각을 압도한다. 이 거대하고 위협적인 풍경이 불길함을 뒷받침한다.
4. `(409)` 외면할 수 없는 호소였다.
   - 후보 점수: duty 55 · concern 35 · foreboding 10
   - 최고 태그: duty
   - 이유: 왓슨은 도움을 요청하는 편지를 외면할 수 없다고 판단한다. 의무감이 그의 선택을 이끌지만, 그 선택은 곧 불길한 이별로 이어진다.
5. `(415)` 그것이 이 세상에서 내가 본 그의 마지막 모습이었다.
   - 후보 점수: foreboding 55 · grief 35 · sadness 10
   - 최고 태그: foreboding
   - 이유: 그 장면이 마지막이었다는 서술이 비극을 강하게 예고한다. 상실의 슬픔은 다음에 닥칠 일을 알고 난 뒤의 회고적 정서로 배어 있다.

## scene_0015 · 문장 416~457

- **tags**: terror
- **확신도**: 98
- **확신도 이유**: 수상한 인물을 목격한 뒤 편지가 함정임을 깨닫고 폭포로 되돌아가지만 홈즈는 사라져 있다. 발자국과 훼손된 가장자리, 메아리만 남은 상황이 공포와 비극을 확정적으로 키운다.
- **캡션**: Terrifying cinematic instrumental with turbulent low strings, pounding percussion, and dissonant surges that evoke rushing water and a desperate search. Intense, chaotic, and chilling, with brief moments of eerie silence.

**근거 문장**

1. `(418)` 기억하건대 그 길을 따라 한 남자가 아주 빠르게 걷고 있었다.
   - 후보 점수: suspicion 50 · foreboding 35 · neutral 15
   - 최고 태그: suspicion
   - 이유: 빠르게 걷는 남자의 모습이 뒤에 밝혀질 위협을 암시한다. 당시에는 정체를 알 수 없어 의심과 불길함이 남는다.
2. `(424)` 그의 얼굴에 놀란 기색이 스쳤고, 그의 눈썹이 처음 꿈틀하는 순간 내 가슴속 심장이 납덩이처럼 내려앉았다.
   - 후보 점수: dread 50 · fear 40 · shock 10
   - 최고 태그: dread
   - 이유: 주인의 놀란 표정을 보자 심장이 내려앉는 반응은 나쁜 소식을 직감하는 공포를 나타낸다. 두려움이 즉각적인 신체 감각으로 표현된다.
3. `(432)` 두려움에 온몸이 저릿한 채로 나는 이미 마을 길을 달려 방금 내려온 오솔길로 향하고 있었다.
   - 후보 점수: fear 55 · urgency 35 · dread 10
   - 최고 태그: fear
   - 이유: 두려움에 온몸이 저릿한 채 달려간다고 직접 서술한다. 홈즈에게 무슨 일이 생겼을지 모른다는 공포가 급박한 행동으로 이어진다.
4. `(436)` 하지만 그의 모습은 어디에도 없었고, 아무리 소리쳐 불러도 소용없었다.
   - 후보 점수: terror 45 · despair 35 · fear 20
   - 최고 태그: terror
   - 이유: 홈즈가 보이지 않고 부름에도 응답이 없다는 사실이 공포를 현실화한다. 그를 찾을 길이 없다는 절망도 함께 생긴다.
5. `(453)` 길 끝에서 몇 야드 떨어진 곳의 흙은 온통 파헤쳐져 진창이 되어 있었고, 협곡 가장자리를 두른 나뭇가지와 고사리는 찢기고 짓밟혀 있었다.
   - 후보 점수: horror 45 · terror 40 · grief 15
   - 최고 태그: horror
   - 이유: 파헤쳐진 흙과 짓밟힌 식물이 격렬한 몸싸움의 흔적으로 읽힌다. 그 흔적은 공포를 불러오고 비극을 암시한다.

## scene_0016 · 문장 458~481

- **tags**: heartbreak
- **확신도**: 96
- **확신도 이유**: 홈즈가 남긴 편지와 담뱃갑은 이별을 확인시키지만, 편지에는 친구를 향한 배려와 대의를 위한 결의가 함께 담겨 있다. 애틋한 슬픔이 장면을 지배한다.
- **캡션**: Heartbreaking, intimate score for solo cello and soft piano, gradually joined by warm strings. Slow and tender, conveying a final letter, a noble sacrifice, and grief held in restraint.

**근거 문장**

1. `(460)` 그 바위 꼭대기에서 무언가 반짝이는 것이 눈에 띄었고, 손을 뻗어 보니 그가 늘 지니고 다니던 은제 담뱃갑이었다.
   - 후보 점수: grief 45 · longing 35 · hope 20
   - 최고 태그: grief
   - 이유: 늘 지니던 물건이 남아 있는 장면은 홈즈의 부재를 실감하게 한다. 개인적인 흔적이 이별의 슬픔과 그리움을 불러온다.
2. `(466)` 나는 모리아티 씨의 호의 덕분에 이 몇 줄을 쓰고 있네.
   - 후보 점수: irony 45 · dread 35 · calm 20
   - 최고 태그: irony
   - 이유: 적의 ‘호의’로 편지를 쓴다는 표현은 죽음을 앞둔 상황의 역설을 드러낸다. 침착한 말투 아래 불길한 긴장이 있다.
3. `(470)` 앞으로 그가 이 사회에 끼칠 해악을 내 손으로 끊어 낼 수 있게 되어 기쁘네.
   - 후보 점수: resolve 45 · relief 30 · sacrifice 25
   - 최고 태그: resolve
   - 이유: 모리아티가 끼칠 해악을 막겠다는 결의와 그 일을 할 수 있다는 기쁨이 드러난다. 자신의 희생을 감수하는 맥락도 강하다.
4. `(472)` 하지만 이미 설명했듯이 내 경력은 어차피 고비에 이르렀고, 이보다 더 내게 어울리는 결말은 있을 수 없을 걸세.
   - 후보 점수: acceptance 45 · sadness 30 · resolve 25
   - 최고 태그: acceptance
   - 이유: 자신의 결말을 받아들이며 담담하게 말한다. 수용의 태도 속에 삶이 끝날 수 있다는 슬픔과 결의가 섞여 있다.
5. `(479)` 그럼 이만, 친애하는 친구여.
   - 후보 점수: tenderness 45 · grief 40 · farewell 15
   - 최고 태그: tenderness
   - 이유: ‘친애하는 친구’라는 호칭이 애정과 다정함을 직접 전한다. 마지막 인사라는 맥락 때문에 이 다정함은 이별의 슬픔과 맞닿는다.

## scene_0017 · 문장 482~490

- **tags**: solemn
- **확신도**: 95
- **확신도 이유**: 사건의 결말과 시신을 찾지 못한 사실, 두 인물이 남긴 의미를 엄숙하게 정리한다. 마지막에는 홈즈의 명예를 지키려는 화자의 단호함이 더해진다.
- **캡션**: Solemn elegiac orchestral music with measured strings, low brass, and a quiet chorale-like harmony. Dignified and mournful, honoring a fallen detective while recalling the terrible depth of the loss.

**근거 문장**

1. `(483)` 전문가들이 조사한 결과, 두 사람의 육탄전은 그런 상황에서라면 그렇게 끝날 수밖에 없었듯이 서로 뒤엉킨 채 비틀거리며 떨어지는 것으로 끝났다는 데 의심의 여지가 거의 없다.
   - 후보 점수: tragic 50 · solemn 35 · horror 15
   - 최고 태그: tragic
   - 이유: 두 사람이 함께 떨어졌다는 결말이 비극을 확정한다. 사건을 조사 결과로 차분히 정리하는 엄숙한 어조도 있다.
2. `(485)` 그리하여 그 소용돌이치는 물과 들끓는 거품의 무시무시한 가마솥 깊은 곳에, 당대의 가장 위험한 범죄자와 가장 뛰어난 법의 수호자가 영원히 잠들게 되었다.
   - 후보 점수: solemn 45 · grief 35 · tragic 20
   - 최고 태그: solemn
   - 이유: 두 인물의 죽음을 ‘영원히 잠들게 되었다’고 장중하게 마무리한다. 상실의 슬픔과 비극성도 분명히 담긴다.
3. `(487)` 일당에 관해서는, 홈즈가 모아 둔 증거가 그들의 조직을 얼마나 철저히 드러냈는지, 그리고 죽은 이의 손이 그들을 얼마나 무겁게 짓눌렀는지 대중도 기억할 것이다.
   - 후보 점수: justice 45 · solemn 40 · triumph 15
   - 최고 태그: justice
   - 이유: 홈즈가 남긴 증거가 범죄 조직을 밝혀냈다는 점에서 정의의 성취가 드러난다. 그 대가가 죽음이어서 승리의 기쁨보다 엄숙함이 크다.
4. `(489)` 그런데도 이제 내가 그의 행적을 분명히 밝힐 수밖에 없게 된 것은, 분별없는 옹호자들 때문이다.
   - 후보 점수: resolve 40 · indignation 35 · solemn 25
   - 최고 태그: resolve
   - 이유: 홈즈의 행적을 밝힐 수밖에 없다고 말하며 진실을 기록하려는 결의를 보인다. 옹호자들에 대한 불쾌감과 엄숙한 책임감이 함께한다.
5. `(490)` 그들은 내가 지금까지 알았던 사람 가운데 가장 훌륭하고 가장 현명한 사람이라고 언제까지나 여길 그 사람을 공격함으로써 그자의 명예를 되살리려 했다.
   - 후보 점수: admiration 45 · indignation 35 · solemn 20
   - 최고 태그: admiration
   - 이유: 홈즈를 가장 훌륭하고 현명한 사람으로 회고하며 존경을 드러낸다. 그의 명예를 훼손하는 이들에 대한 분노도 담겨 있다.
