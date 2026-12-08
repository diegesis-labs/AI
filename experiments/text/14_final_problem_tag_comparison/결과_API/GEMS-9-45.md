# GEMS-9-45 결과

원본: `GEMS-9-45.json`, `GEMS-9-45.captions.json`
장면 17개

## 채점 기준 (모델이 정함)

- **문장 점수**: 문장 자체의 정서 어휘와 사건의 정서적 함의를 근거로, 태그 차원별로 상대 점수를 매긴다. 점수가 높을수록 해당 문장이 그 차원의 감정을 더 강하게 드러내며, 후보 점수의 합은 100으로 한다.
- **확신도**: 장면 안에서 반복되는 정서 단서의 일관성, 강도, 그리고 다른 차원으로 해석될 여지를 기준으로 대표 태그의 확신도를 매긴다. 100에 가까울수록 대표 태그가 분명하고 다른 해석의 여지가 적으며, 낮을수록 정서가 혼재하거나 근거가 약하다.

## scene_0001 · 문장 0~11

- **gems**: sadness
- **tags**: sorrowful
- **확신도**: 91
- **확신도 이유**: 무거운 마음, 빈자리, 기록의 마지막이라는 상실과 종결의 단서가 장면 전반에 반복되어 슬픔이 뚜렷하다.
- **캡션**: A somber Victorian mystery score with restrained piano, muted strings, and a slow, elegiac cello melody; reflective and sorrowful, suggesting a friend's loss and a final account of events.

**근거 문장**

1. `(0)` 무거운 마음으로 펜을 든다.
   - 후보 점수: sadness 80 · nostalgia 15 · tension 5
   - 최고 태그: sadness
   - 이유: ‘무거운 마음’이 직접적으로 침잠한 슬픔을 드러내며, 회상과 불안의 기색은 부차적이다.
2. `(1)` 내 친구 셜록 홈즈 씨를 남다른 사람으로 만들었던 그 비범한 재능을 기록하는 것도 이 글이 마지막이 될 것이다.
   - 후보 점수: sadness 55 · nostalgia 40 · power 5
   - 최고 태그: sadness
   - 이유: 기록이 마지막이라는 종결감이 슬픔을 이끌고, 친구의 과거를 돌아보는 향수가 함께 나타난다.
3. `(5)` 두 해가 흘렀어도 좀처럼 메워지지 않는 빈자리를 내 삶에 남긴 그 사건에 대해서는 아무 말도 하지 않으려 했다.
   - 후보 점수: sadness 75 · nostalgia 20 · tension 5
   - 최고 태그: sadness
   - 이유: ‘메워지지 않는 빈자리’가 지속되는 상실감을 직접 강조하므로 슬픔 점수가 가장 높다.
4. `(6)` 그러나 최근 제임스 모리아티 대령이 형의 명예를 옹호하며 발표한 편지들 때문에 나는 어쩔 수 없이 다시 펜을 들게 되었고, 일어난 일을 있는 그대로 세상에 밝히는 수밖에 없게 되었다.
   - 후보 점수: sadness 45 · tension 35 · power 20
   - 최고 태그: sadness
   - 이유: 마지못해 과거의 사건을 다시 꺼내는 정서가 중심이며, 진실을 밝히려는 결의와 긴박함은 보조적이다.
5. `(11)` 모리아티 교수와 셜록 홈즈 씨 사이에 실제로 어떤 일이 있었는지 처음으로 밝히는 것은 내가 해야 할 일이다.
   - 후보 점수: sadness 45 · power 35 · tension 20
   - 최고 태그: sadness
   - 이유: 슬픈 사건을 기록하는 장면의 마무리로 읽히며, 의무감과 진실을 밝히려는 결의도 분명하다.

## scene_0002 · 문장 12~16

- **gems**: nostalgia
- **tags**: nostalgic
- **확신도**: 78
- **확신도 이유**: 지난 관계의 변화와 과거 기록을 회고하는 문장들이 중심이다. 정서는 비교적 담담하지만 향수와 거리감이 명확하다.
- **캡션**: A nostalgic late-Victorian chamber piece with gentle piano, warm strings, and a leisurely waltz-like pulse; wistful and intimate, recalling a friendship gradually changed by time and distance.

**근거 문장**

1. `(12)` 기억하는 분들도 있겠지만, 내가 결혼한 뒤 개업의로 일하기 시작하면서 홈즈와 나 사이의 아주 가까웠던 관계는 어느 정도 달라졌다.
   - 후보 점수: nostalgia 70 · sadness 25 · peacefulness 5
   - 최고 태그: nostalgia
   - 이유: 가까웠던 과거의 관계를 돌아보며 변화를 말하므로 향수가 두드러진다.
2. `(13)` 그는 수사에 동행이 필요할 때면 여전히 이따금 나를 찾아왔지만, 그런 일은 점점 뜸해졌다.
   - 후보 점수: nostalgia 55 · sadness 40 · peacefulness 5
   - 최고 태그: nostalgia
   - 이유: 함께하던 시간이 줄어드는 일을 회고하는 정서가 중심이며, 관계의 소원함이 슬픔을 더한다.
3. `(14)` 기록을 뒤져 보니 1890년에 내가 남겨 둔 사건은 세 건뿐이다.
   - 후보 점수: nostalgia 55 · peacefulness 30 · sadness 15
   - 최고 태그: nostalgia
   - 이유: 지난 기록을 되짚는 서술이므로 회고성이 주된 정서 단서다.
4. `(15)` 그해 겨울부터 1891년 이른 봄까지, 나는 그가 프랑스 정부의 의뢰로 아주 중대한 사건을 맡았다는 소식을 신문에서 보았고, 나르본과 님에서 보낸 그의 짧은 편지 두 통을 받았다.
   - 후보 점수: nostalgia 60 · power 25 · tension 15
   - 최고 태그: nostalgia
   - 이유: 과거의 계절과 편지를 구체적으로 떠올리는 회고가 중심이며, 사건의 중대함은 보조적인 긴장 요소다.
5. `(16)` 편지로 미루어 보아 그는 프랑스에 오래 머물 것 같았다.
   - 후보 점수: nostalgia 50 · sadness 30 · peacefulness 20
   - 최고 태그: nostalgia
   - 이유: 과거의 편지를 근거로 한 담담한 회고가 앞서며, 떨어져 지낼 것이라는 거리감이 슬픔을 보탠다.

## scene_0003 · 문장 17~53

- **gems**: tension
- **tags**: nervous
- **확신도**: 91
- **확신도 이유**: 뜻밖의 방문, 추적과 위협에 대한 고백, 상처 입은 손과 은밀한 탈출 요청이 이어져 경계와 불안이 강하게 누적된다.
- **캡션**: A nervous suspense cue with a low pulsing cello, delicate ticking percussion, and sparse piano notes; restrained at first, then quietly tightening as danger approaches in a lamplit room.

**근거 문장**

1. `(17)` 그러니 4월 24일 저녁, 그가 내 진료실로 걸어 들어오는 것을 보고 나는 꽤 놀랐다.
   - 후보 점수: tension 65 · joyful_activation 20 · nostalgia 15
   - 최고 태그: tension
   - 이유: 예상하지 못한 방문에 놀라는 반응이 장면의 긴장을 시작한다.
2. `(18)` 그는 평소보다 훨씬 더 창백하고 야위어 보였다.
   - 후보 점수: tension 60 · sadness 30 · nostalgia 10
   - 최고 태그: tension
   - 이유: 창백하고 야윈 모습이 위기와 신경 소모를 암시해 긴장감을 높인다.
3. `(24)` “뭔가 두려운 건가?” 내가 물었다.
   - 후보 점수: tension 85 · sadness 10 · peacefulness 5
   - 최고 태그: tension
   - 이유: 두려움이 있는지를 직접 묻는 대사라 긴장 차원의 근거가 강하다.
4. `(25)` “음, 그렇다네.”
   - 후보 점수: tension 90 · sadness 5 · power 5
   - 최고 태그: tension
   - 이유: 위험을 두려워한다고 명시적으로 인정해 불안의 강도가 높다.
5. `(27)` “공기총이.”
   - 후보 점수: tension 90 · power 5 · sadness 5
   - 최고 태그: tension
   - 이유: 무기를 지목해 실제 위협이 가까이 있음을 드러낸다.

## scene_0004 · 문장 54~80

- **gems**: tension
- **tags**: tense
- **확신도**: 88
- **확신도 이유**: 모리아티라는 숨은 범죄 조직의 수장이 소개되고, 그를 막아야 한다는 홈즈의 절박함과 추적의 긴박성이 반복된다.
- **캡션**: A dark, cerebral detective-thriller score with low strings, measured piano, and subtle dissonance; tense and calculating, evoking a hidden criminal mastermind and a dangerous web of intrigue.

**근거 문장**

1. `(54)` “자네는 아마 모리아티 교수라는 이름을 들어 본 적이 없겠지?” 그가 말했다.
   - 후보 점수: tension 65 · wonder 20 · peacefulness 15
   - 최고 태그: tension
   - 이유: 정체불명의 인물을 꺼내는 질문이 위협적인 설명의 도입부로 기능한다.
2. `(56)` “그래, 바로 그게 이 일의 천재성이자 놀라운 점일세!” 그가 외쳤다.
   - 후보 점수: tension 55 · wonder 40 · power 5
   - 최고 태그: tension
   - 이유: ‘놀라운 점’에는 경탄도 있으나, 범죄자의 은밀함에 대한 위협 인식이 장면의 긴장과 맞닿는다.
3. `(57)` “그자는 런던 구석구석에 스며 있는데, 그 이름을 들어 본 사람은 아무도 없네.
   - 후보 점수: tension 80 · wonder 10 · sadness 10
   - 최고 태그: tension
   - 이유: 도시 곳곳에 숨어 있으면서도 알려지지 않은 범죄자의 존재가 불안을 키운다.
4. `(60)` 내가 그자를 쓰러뜨릴 수만 있다면, 이 사회를 그자에게서 해방할 수만 있다면, 나는 내 경력이 정점에 이르렀다고 여기고 좀 더 평온한 삶으로 돌아설 각오가 되어 있네.
   - 후보 점수: tension 50 · power 40 · peacefulness 10
   - 최고 태그: tension
   - 이유: 사회적 위협을 제거해야 한다는 절박한 목표가 중심이며, 영웅적 결의가 함께 드러난다.
5. `(62)` 하지만 왓슨, 모리아티 교수 같은 자가 아무 제지도 받지 않고 런던 거리를 활보하고 있다고 생각하면 나는 편히 쉴 수가 없네.
   - 후보 점수: tension 85 · sadness 10 · power 5
   - 최고 태그: tension
   - 이유: 위험한 범죄자가 활보한다는 생각에 쉴 수 없다는 말이 지속적인 불안을 직접 드러낸다.

## scene_0005 · 문장 81~112

- **gems**: tension
- **tags**: tense
- **확신도**: 90
- **확신도 이유**: 거대한 범죄 조직의 작동 방식과 홈즈가 그물을 조여 체포하려는 계획이 설명되며, 실패 가능성과 시간 제한이 긴장을 고조시킨다.
- **캡션**: A taut orchestral mystery cue with repeating low-string ostinatos, shadowy brass, and a slow-building pulse; ominous and strategic, as a criminal network closes in on the brink of exposure.

**근거 문장**

1. `(81)` “그자는 범죄계의 나폴레옹일세, 왓슨.
   - 후보 점수: tension 60 · power 35 · wonder 5
   - 최고 태그: tension
   - 이유: 강력한 범죄자의 위상을 강조해 위협감을 만들며, 권력의 인상도 동반한다.
2. `(82)` 이 대도시에서 일어나는 악행의 절반, 그리고 드러나지 않은 범죄의 거의 전부를 그자가 꾸미고 있네.
   - 후보 점수: tension 85 · power 10 · sadness 5
   - 최고 태그: tension
   - 이유: 도시의 광범위한 범죄가 한 사람에게서 비롯된다는 설명이 강한 위협과 불안을 준다.
3. `(85)` 그는 거미줄 한가운데 앉은 거미처럼 꼼짝도 하지 않네.
   - 후보 점수: tension 80 · wonder 10 · power 10
   - 최고 태그: tension
   - 이유: 거미줄 한가운데서 모든 것을 통제하는 이미지가 포위감과 위협을 강조한다.
4. `(92)` 그러면 교수에게 말이 전해지고, 일이 계획되어 실행되네.
   - 후보 점수: tension 75 · power 20 · peacefulness 5
   - 최고 태그: tension
   - 이유: 범죄가 조직적으로 계획되고 실행되는 과정이 잠재적 위험을 구체화한다.
5. `(110)` 그러면 교수는 일당의 주요 인물들과 함께 경찰에 넘어가게 되지.
   - 후보 점수: tension 55 · power 40 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 체포 계획의 성취 가능성이 드러나지만, 그 실행을 앞둔 긴박한 작전의 맥락이 우세하다.

## scene_0006 · 문장 113~195

- **gems**: tension
- **tags**: tense
- **확신도**: 94
- **확신도 이유**: 모리아티의 직접 방문과 협박, 총을 둔 대치, 서로의 파멸을 예고하는 말이 이어져 장면의 긴장감이 강하고 일관된다.
- **캡션**: A tense chamber-thriller score built from restrained strings, dark piano, and uneasy pauses; controlled and confrontational, capturing a face-to-face encounter between two brilliant, evenly matched adversaries.

**근거 문장**

1. `(113)` “모리아티 교수 모르게 이 일을 해낼 수 있었다면 아무 문제가 없었을 걸세.
   - 후보 점수: tension 70 · power 20 · sadness 10
   - 최고 태그: tension
   - 이유: 적이 계획을 알아차렸다는 전제가 뒤따를 위험을 예고한다.
2. `(117)` 분명히 말하지만, 친구, 그 소리 없는 대결을 자세히 기록할 수만 있다면 탐정의 역사에서 가장 눈부신 공방전으로 남을 걸세.
   - 후보 점수: tension 70 · power 25 · wonder 5
   - 최고 태그: tension
   - 이유: ‘대결’과 ‘공방전’이 치열한 맞대응을 나타내며 긴장이 중심이다.
3. `(122)` 그런데 내가 방에 앉아 그 일을 곰곰이 생각하고 있을 때, 문이 열리더니 모리아티 교수가 내 앞에 서 있었네.
   - 후보 점수: tension 90 · wonder 5 · power 5
   - 최고 태그: tension
   - 이유: 추적하던 적이 갑자기 눈앞에 나타나 위협이 즉각적인 현실이 된다.
4. `(132)` 사실 그가 들어오는 순간 나는 내가 극도로 위험한 처지에 놓였다는 것을 곧바로 알아차렸네.
   - 후보 점수: tension 95 · sadness 3 · power 2
   - 최고 태그: tension
   - 이유: ‘극도로 위험한 처지’라는 표현이 절박한 위기감을 직접 나타낸다.
5. `(168)` 당신이 가로막고 있는 건 한 개인이 아니라 거대한 조직이오.
   - 후보 점수: tension 80 · power 15 · sadness 5
   - 최고 태그: tension
   - 이유: 개인의 대결을 거대한 조직과의 충돌로 확장해 위협감을 강화한다.

## scene_0007 · 문장 196~213

- **gems**: tension
- **tags**: agitated
- **확신도**: 95
- **확신도 이유**: 마차 돌진, 낙하하는 벽돌, 곤봉 습격 등 암살 시도가 연이어 보고되어 급박하고 동요된 정서가 선명하다.
- **캡션**: An agitated Victorian chase cue with urgent strings, brisk timpani, and sharp orchestral accents; restless and dangerous, driving forward through a series of near-fatal attacks in the city.

**근거 문장**

1. `(199)` 벤팅크 가에서 웰벡 가 교차로로 이어지는 모퉁이를 지날 때, 말 두 마리가 끄는 짐마차 한 대가 맹렬한 속도로 모퉁이를 돌아 번개처럼 내게 달려들었지.
   - 후보 점수: tension 95 · power 3 · joyful_activation 2
   - 최고 태그: tension
   - 이유: 맹렬하게 돌진하는 마차가 생명의 위협을 주는 급박한 사건이다.
2. `(200)` 나는 인도로 몸을 날려 간발의 차로 목숨을 건졌네.
   - 후보 점수: tension 95 · power 3 · sadness 2
   - 최고 태그: tension
   - 이유: 간발의 차로 목숨을 건졌다는 표현이 극도의 위기감을 나타낸다.
3. `(203)` 그런데 비어 가를 걸어 내려가는데 어느 집 지붕에서 벽돌 한 장이 떨어져 내 발치에서 산산조각이 났네.
   - 후보 점수: tension 90 · surprise 0 · sadness 10
   - 최고 태그: tension
   - 이유: 머리 위에서 벽돌이 떨어지는 상황이 다시 한번 목숨을 위협한다.
4. `(208)` 그리고 지금 자네에게 오는 길에 곤봉을 든 불한당에게 습격을 당했지.
   - 후보 점수: tension 95 · power 3 · sadness 2
   - 최고 태그: tension
   - 이유: 무장한 공격자의 습격이 반복되는 위협을 직접 드러낸다.
5. `(210)` 하지만 장담하건대, 내가 앞니를 후려치다 주먹 관절이 까진 그 신사와, 아마 지금쯤 10마일 떨어진 곳에서 칠판에 문제를 풀고 있을 그 얌전한 수학 선생 사이에는 어떤 연관도 결코 밝혀지지 않을 걸세.
   - 후보 점수: tension 75 · power 20 · wonder 5
   - 최고 태그: tension
   - 이유: 습격자와 배후의 연결이 밝혀지지 않을 것이라는 말이 조직의 은밀함과 위협을 부각한다.

## scene_0008 · 문장 214~254

- **gems**: tension
- **tags**: nervous
- **확신도**: 87
- **확신도 이유**: 위험을 피해 달아나려는 계획과 세부 지시가 이어진다. 두 사람의 협력이 보이지만 도피가 필요한 위기감이 장면을 지배한다.
- **캡션**: A suspenseful travel-escape score with quiet ticking percussion, nimble strings, and low piano pulses; nervous but purposeful, suggesting coded instructions, hurried departures, and a fugitive journey across Europe.

**근거 문장**

1. `(217)` 계획은 다 세워 두었으니 모든 게 잘될 걸세.
   - 후보 점수: tension 55 · peacefulness 25 · power 20
   - 최고 태그: tension
   - 이유: 계획으로 불안을 통제하려 하지만, 위기 상황에서의 안심시키기라는 맥락이 긴장을 남긴다.
2. `(220)` 그러니 경찰이 움직일 수 있게 될 때까지 남은 며칠 동안 몸을 피하는 게 상책이라는 건 분명하네.
   - 후보 점수: tension 85 · power 10 · peacefulness 5
   - 최고 태그: tension
   - 이유: 경찰이 움직일 때까지 숨어야 한다는 필요가 위협의 지속성을 보여 준다.
3. `(229)` 이보게 왓슨, 부디 한 치도 어김없이 따라 주게.
   - 후보 점수: tension 75 · power 20 · tenderness 5
   - 최고 태그: tension
   - 이유: 실수 없이 따르라는 당부에 작전의 긴박함과 위험이 담겨 있다.
4. `(230)` 자네는 이제 나와 한편이 되어 유럽에서 가장 영리한 악당과 가장 강력한 범죄 조직을 상대로 2인조 승부를 벌이는 셈이니까.
   - 후보 점수: tension 65 · power 30 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 범죄 조직과의 대결이라는 위협이 중심이며, 동료와 맞서는 결의가 부차적으로 나타난다.
5. `(240)` 그 마차에 오르면 대륙행 급행열차 시간에 맞춰 빅토리아 역에 도착할 걸세.”
   - 후보 점수: tension 60 · power 20 · peacefulness 20
   - 최고 태그: tension
   - 이유: 탈출 경로의 구체적인 시간표가 추격을 피해야 하는 긴박한 계획의 일부다.

## scene_0009 · 문장 255~308

- **gems**: tension
- **tags**: nervous
- **확신도**: 92
- **확신도 이유**: 홈즈가 나타나지 않는 초조함, 정체를 감춘 변장, 역에서의 추격과 하숙방 방화 소식이 연달아 전개되어 긴장이 높다.
- **캡션**: A stealthy train-platform suspense cue with muted strings, a soft mechanical rhythm, and restrained piano; anxious and conspiratorial, building toward the reveal of a disguised friend and a pursuer left behind.

**근거 문장**

1. `(258)` 이제 걱정거리는 홈즈가 나타나지 않는다는 것뿐이었다.
   - 후보 점수: tension 80 · sadness 15 · nostalgia 5
   - 최고 태그: tension
   - 이유: 약속한 홈즈가 보이지 않아 생기는 걱정이 직접적인 불안으로 나타난다.
2. `(260)` 나는 여행객들과 배웅 나온 사람들 사이에서 날렵한 친구의 모습을 찾았지만 허사였다.
   - 후보 점수: tension 70 · sadness 20 · nostalgia 10
   - 최고 태그: tension
   - 이유: 기다리는 사람을 찾지 못해 상황이 틀어질 수 있다는 불안이 커진다.
3. `(268)` 그가 오지 않는 것은 밤사이 무슨 변을 당했기 때문이 아닐까 하는 생각이 들자 오싹한 두려움이 밀려왔다.
   - 후보 점수: tension 95 · sadness 3 · wonder 2
   - 최고 태그: tension
   - 이유: 친구에게 변고가 생겼을지 모른다는 생각과 ‘오싹한 두려움’이 긴장을 극대화한다.
4. `(275)` 한순간 주름이 펴지고, 턱에 닿을 듯하던 코가 제자리로 물러나고, 튀어나왔던 아랫입술이 들어가며 우물거리던 입이 멈추고, 흐릿하던 눈에 다시 불꽃이 돌아오고, 구부정하던 몸이 쭉 펴졌다.
   - 후보 점수: tension 65 · wonder 30 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 변장이 풀리는 놀라운 순간이지만, 추격을 피해 숨어든 정체 공개라는 긴박한 맥락이 더 강하다.
5. `(283)` 뒤를 돌아보니 키 큰 남자 하나가 군중을 사납게 헤치며 다가오면서, 기차를 세우라는 듯 손을 흔들고 있었다.
   - 후보 점수: tension 90 · power 5 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 모리아티가 역에서 따라붙어 기차를 세우려는 행동이 즉각적인 추격 위협을 만든다.

## scene_0010 · 문장 309~346

- **gems**: tension
- **tags**: tense
- **확신도**: 91
- **확신도 이유**: 추격자가 따라잡을 가능성을 따지고, 체포를 피하기 위해 경로를 바꾸는 장면이다. 적의 능력과 시간에 쫓기는 불안이 지속된다.
- **캡션**: A brisk pursuit score with driving strings, pulsing low brass, and rhythmic percussion; tense and resourceful, evoking a narrow escape by rail through the English countryside.

**근거 문장**

1. `(310)` 이보게 왓슨, 그자가 지적으로 나와 완전히 같은 수준이라고 했을 때 자네는 그 뜻을 제대로 알아듣지 못한 모양이군.
   - 후보 점수: tension 75 · power 20 · wonder 5
   - 최고 태그: tension
   - 이유: 적을 결코 얕볼 수 없다는 경고가 추격의 위험을 부각한다.
2. `(316)` “특별 열차를 전세 내겠지.”
   - 후보 점수: tension 80 · power 15 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 추적자가 특별 열차까지 동원해 따라올 것이라는 예상이 긴박함을 만든다.
3. `(320)` 그자는 거기서 우리를 따라잡을 걸세.
   - 후보 점수: tension 95 · sadness 3 · power 2
   - 최고 태그: tension
   - 이유: 추격자가 곧 따라잡을 것이라는 위협이 직접적으로 제시된다.
4. `(328)` “캔터베리에서 내리는 거지.”
   - 후보 점수: tension 70 · power 25 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 추격을 피하려는 즉각적인 우회 결정이 위험을 벗어나려는 긴박함을 드러낸다.
5. `(344)` “나를 죽이려 들었을 게 조금도 의심할 여지가 없지.
   - 후보 점수: tension 95 · sadness 3 · power 2
   - 최고 태그: tension
   - 이유: 추격자의 목적이 살해일 것이라고 단언해 위협의 심각성을 극단적으로 높인다.

## scene_0011 · 문장 347~366

- **gems**: sadness
- **tags**: sorrowful
- **확신도**: 86
- **확신도 이유**: 모리아티가 빠져나갔다는 소식으로 계획이 좌절되고, 홈즈는 왓슨을 돌려보내려 한다. 상실감과 불길한 결별의 기운이 강하다.
- **캡션**: A melancholy chamber piece with mournful cello, soft piano, and subdued strings; sorrowful yet loyal, reflecting a failed plan, a vanished enemy, and friends choosing to remain together.

**근거 문장**

1. `(349)` 홈즈는 전보를 찢어 열어 보더니 쓰라린 욕설을 내뱉으며 벽난로 속에 내던졌다.
   - 후보 점수: sadness 55 · tension 40 · anger 5
   - 최고 태그: sadness
   - 이유: 계획이 어그러진 실망과 좌절이 드러나며, 분노와 긴장도 함께 배어 있다.
2. `(350)` “이럴 줄 알았어야 했는데!” 그가 신음하듯 말했다.
   - 후보 점수: sadness 60 · tension 35 · power 5
   - 최고 태그: sadness
   - 이유: 신음하듯 내뱉는 후회와 좌절이 실망스러운 정서를 이끈다.
3. `(351)` “그자가 빠져나갔네!”
   - 후보 점수: sadness 55 · tension 40 · power 5
   - 최고 태그: sadness
   - 이유: 오랫동안 준비한 체포 계획의 실패가 실망을 낳고, 적의 탈출이 긴장을 남긴다.
4. `(357)` 왓슨, 자네는 영국으로 돌아가는 게 좋겠네.
   - 후보 점수: sadness 55 · tension 35 · tenderness 10
   - 최고 태그: sadness
   - 이유: 위험을 이유로 동료를 돌려보내려는 말에 이별의 슬픔과 우려가 담겨 있다.
5. `(366)` 우리는 스트라스부르의 식당에 앉아 30분 동안 그 문제로 옥신각신했지만, 그날 밤 우리는 다시 길을 떠나 제네바로 향하고 있었다.
   - 후보 점수: sadness 45 · tenderness 35 · tension 20
   - 최고 태그: sadness
   - 이유: 돌아가라는 요청과 거부가 동료 간의 애정을 드러내지만, 실패 이후의 불길한 상황이 장면을 지배한다.

## scene_0012 · 문장 367~377

- **gems**: tension
- **tags**: nervous
- **확신도**: 80
- **확신도 이유**: 아름다운 산악 풍경이 잠시 안정감을 주지만, 홈즈가 그림자를 의식하고 위험을 살피며 낙석까지 발생해 경계심이 우세하다.
- **캡션**: An atmospheric alpine mystery score with spacious strings, faint piano, and low ominous drones; beautiful and uneasy, balancing snowy mountain scenery with the constant fear of being followed.

**근거 문장**

1. `(367)` 우리는 즐거운 일주일 동안 론 계곡을 따라 올라갔고, 로이크에서 길을 꺾어 아직 눈이 깊이 쌓인 겜미 고개를 넘은 뒤 인터라켄을 거쳐 마이링겐에 이르렀다.
   - 후보 점수: peacefulness 45 · tension 35 · joyful_activation 20
   - 최고 태그: peacefulness
   - 이유: 여행의 즐거움과 경관이 평온한 인상을 주지만, 장면 전체에는 추적에 대한 경계가 남아 있다.
2. `(368)` 아래로는 봄의 연초록, 위로는 겨울의 순백이 펼쳐진 아름다운 여행이었다.
   - 후보 점수: peacefulness 65 · wonder 25 · nostalgia 10
   - 최고 태그: peacefulness
   - 이유: 봄과 겨울의 아름다운 풍경 묘사가 차분한 감상과 평온함을 불러온다.
3. `(370)` 소박한 알프스 마을에서도, 인적 없는 산길에서도, 재빠르게 사방을 훑는 그의 눈과 스쳐 지나가는 얼굴 하나하나를 날카롭게 살피는 모습을 보면 알 수 있었다.
   - 후보 점수: tension 85 · peacefulness 10 · power 5
   - 최고 태그: tension
   - 이유: 휴식처에서도 주변을 날카롭게 살피는 행동이 지속적인 불안과 경계를 드러낸다.
4. `(373)` 오른쪽 산등성이에서 떨어져 나온 커다란 바위 하나가 요란하게 굴러 내려와 우리 뒤의 호수로 굉음을 내며 떨어졌다.
   - 후보 점수: tension 85 · wonder 10 · power 5
   - 최고 태그: tension
   - 이유: 큰 바위가 굴러 떨어지는 돌발 상황이 위험을 연상시켜 긴장을 조성한다.
5. `(377)` 다만 예상했던 일이 그대로 일어나는 것을 보는 사람 같은 표정으로 나를 보며 미소 지었다.
   - 후보 점수: tension 75 · nostalgia 10 · peacefulness 15
   - 최고 태그: tension
   - 이유: 낙석을 예상된 위협처럼 받아들이는 홈즈의 표정이 지속적인 경계감을 뒷받침한다.

## scene_0013 · 문장 378~386

- **gems**: power
- **tags**: heroic
- **확신도**: 85
- **확신도 이유**: 홈즈가 침울함 대신 활기를 보이고, 자신의 경력과 사회에 기여한 일을 담담하게 되돌아보며 마지막 임무를 영광으로 받아들인다.
- **캡션**: A quietly heroic orchestral theme with noble strings, warm French horn, and a steady measured rise; resolute and reflective, expressing a detective's pride in a life devoted to justice.

**근거 문장**

1. `(378)` 그러나 그토록 경계하면서도 그는 결코 침울해하지 않았다.
   - 후보 점수: power 55 · tension 30 · peacefulness 15
   - 최고 태그: power
   - 이유: 위험 속에서도 침울해지지 않는 태도에서 내면의 강인함이 드러난다.
2. `(379)` 오히려 그가 그토록 활기에 넘치는 모습은 본 기억이 없을 정도였다.
   - 후보 점수: power 60 · joyful_activation 35 · tension 5
   - 최고 태그: power
   - 이유: 활기와 에너지가 두드러지지만, 장면의 중심은 임무를 향한 영웅적 기개다.
3. `(381)` “왓슨, 내 삶이 완전히 헛되지는 않았다고 말해도 될 것 같네.” 그가 말했다.
   - 후보 점수: power 60 · nostalgia 25 · sadness 15
   - 최고 태그: power
   - 이유: 자신의 삶과 업적을 돌아보는 말에 성취감과 자부심이 담겨 있다.
4. `(383)` 내가 있었기에 런던의 공기는 조금 더 맑아졌지.
   - 후보 점수: power 75 · peacefulness 15 · nostalgia 10
   - 최고 태그: power
   - 이유: 자신의 활동이 사회를 더 안전하게 만들었다는 확신에서 영웅적 성취감이 나타난다.
5. `(386)` 유럽에서 가장 위험하고 유능한 범죄자를 붙잡거나 없애서 내 경력에 마지막 영광을 씌우는 날, 자네의 회고록도 끝을 맺게 될 걸세.”
   - 후보 점수: power 80 · tension 15 · sadness 5
   - 최고 태그: power
   - 이유: 마지막 임무를 경력의 영광으로 여기는 말이 영웅적 결의와 힘을 강하게 드러낸다.

## scene_0014 · 문장 387~415

- **gems**: tension
- **tags**: tense
- **확신도**: 84
- **확신도 이유**: 폭포의 압도적이고 위험한 풍경이 위협적인 분위기를 만들고, 왓슨이 홈즈를 홀로 두고 떠나는 장면이 불길한 예감을 강화한다.
- **캡션**: A foreboding cinematic score with deep strings, dissonant brass, and rumbling percussion; vast and ominous, conjuring a towering mountain waterfall, a perilous path, and a fateful separation.

**근거 문장**

1. `(394)` 다만 그는 산 중턱쯤에 있는 라이헨바흐 폭포를 지날 때는 꼭 조금 돌아가서라도 구경하고 가라고 신신당부했다.
   - 후보 점수: wonder 40 · tension 45 · peacefulness 15
   - 최고 태그: tension
   - 이유: 폭포를 보라는 권유 자체는 경관에 대한 감상을 암시하지만, 이어질 위협적인 장소 분위기를 예고한다.
2. `(395)` 그곳은 정말로 무시무시한 곳이었다.
   - 후보 점수: tension 85 · wonder 10 · sadness 5
   - 최고 태그: tension
   - 이유: ‘무시무시한’이라는 직접적인 평가가 위협과 불안을 뚜렷하게 표현한다.
3. `(396)` 눈 녹은 물로 불어난 급류가 엄청난 심연으로 곤두박질치고, 그 심연에서는 불타는 집에서 피어오르는 연기처럼 물보라가 뭉게뭉게 솟구쳤다.
   - 후보 점수: tension 70 · wonder 25 · power 5
   - 최고 태그: tension
   - 이유: 장엄한 물보라의 시각적 인상도 있지만, 심연으로 곤두박질치는 급류가 위험과 긴장을 앞세운다.
4. `(400)` 끝없이 굉음을 내며 쏟아져 내리는 기다란 초록 물줄기와, 끝없이 쉭쉭거리며 솟구치는 두껍게 일렁이는 물보라의 장막이 쉴 새 없이 소용돌이치고 울부짖어 사람을 어지럽게 했다.
   - 후보 점수: tension 65 · wonder 30 · power 5
   - 최고 태그: tension
   - 이유: 압도적인 자연의 장관은 경탄을 자아낼 수 있으나, 울부짖고 어지럽게 하는 묘사가 불안정한 긴장을 강조한다.
5. `(415)` 그것이 이 세상에서 내가 본 그의 마지막 모습이었다.
   - 후보 점수: sadness 55 · tension 35 · nostalgia 10
   - 최고 태그: sadness
   - 이유: 이 문장만 보면 마지막 모습을 되돌아보는 슬픔이 가장 강하다. 다만 장면 전체의 위험하고 불길한 폭포 장면과 이별의 예감이 긴장 태그를 뒷받침한다.

## scene_0015 · 문장 416~457

- **gems**: sadness
- **tags**: sorrowful
- **확신도**: 94
- **확신도 이유**: 속임수를 알아차린 순간부터 홈즈의 흔적만 남은 현장을 확인하고 추락의 정황을 읽어 내는 과정까지 상실과 비탄이 일관되게 고조된다.
- **캡션**: A tragic suspense score with trembling strings, sparse piano, and a dark swelling low register; grief-stricken and haunting, following a desperate search toward a roaring, seemingly bottomless gorge.

**근거 문장**

1. `(424)` 그의 얼굴에 놀란 기색이 스쳤고, 그의 눈썹이 처음 꿈틀하는 순간 내 가슴속 심장이 납덩이처럼 내려앉았다.
   - 후보 점수: sadness 75 · tension 20 · wonder 5
   - 최고 태그: sadness
   - 이유: 불길한 진실을 알아차리며 심장이 내려앉는 반응이 충격과 슬픔을 함께 드러낸다.
2. `(432)` 두려움에 온몸이 저릿한 채로 나는 이미 마을 길을 달려 방금 내려온 오솔길로 향하고 있었다.
   - 후보 점수: tension 55 · sadness 40 · power 5
   - 최고 태그: tension
   - 이유: 이 문장에서는 두려움과 급히 달려가는 동작이 긴장을 가장 직접적으로 나타내지만, 장면의 슬픈 깨달음과 연결된다.
3. `(435)` 홈즈의 등산 지팡이는 내가 그를 두고 떠난 그 바위에 여전히 기대어 있었다.
   - 후보 점수: sadness 70 · tension 25 · nostalgia 5
   - 최고 태그: sadness
   - 이유: 남겨진 지팡이가 홈즈의 부재를 암시해 상실감과 비탄을 불러온다.
4. `(440)` 한쪽은 깎아지른 암벽이고 다른 쪽은 아찔한 낭떠러지인 폭 3피트의 그 오솔길에 남아 있다가 적에게 따라잡힌 것이다.
   - 후보 점수: sadness 60 · tension 35 · wonder 5
   - 최고 태그: sadness
   - 이유: 위험한 장소에서 홈즈가 적에게 붙잡혔다는 추론이 상실의 비극성을 높이며 긴장도 남긴다.
5. `(457)` 그러나 내 귀에 되돌아온 것은 폭포가 내지르는, 반쯤은 사람의 외침 같은 그 소리뿐이었다.
   - 후보 점수: sadness 70 · tension 25 · wonder 5
   - 최고 태그: sadness
   - 이유: 부름에 사람의 대답 대신 폭포 소리만 돌아오는 장면이 고독과 상실을 강하게 표현한다.

## scene_0016 · 문장 458~481

- **gems**: tenderness
- **tags**: affectionate
- **확신도**: 88
- **확신도 이유**: 홈즈가 남긴 편지와 담뱃갑, 왓슨과 부인에게 전하는 안부가 두 친구 사이의 애정과 배려를 중심에 둔다. 죽음을 앞둔 상황의 슬픔도 뚜렷하다.
- **캡션**: A tender farewell theme for solo piano and warm cello, slow and intimate with delicate strings; affectionate and bittersweet, conveying a final letter, enduring friendship, and quiet sacrifice.

**근거 문장**

1. `(460)` 그 바위 꼭대기에서 무언가 반짝이는 것이 눈에 띄었고, 손을 뻗어 보니 그가 늘 지니고 다니던 은제 담뱃갑이었다.
   - 후보 점수: tenderness 50 · sadness 40 · nostalgia 10
   - 최고 태그: tenderness
   - 이유: 늘 지니던 물건을 통해 친구의 흔적을 마주하는 애정 어린 기억이 드러나며, 상실의 슬픔도 강하다.
2. `(462)` 펼쳐 보니 그의 수첩에서 뜯어낸 종이 세 장이었고, 나에게 쓴 것이었다.
   - 후보 점수: tenderness 55 · sadness 40 · nostalgia 5
   - 최고 태그: tenderness
   - 이유: 죽음을 앞둔 친구가 화자에게 남긴 글이라는 점에서 관계의 애정과 배려가 중심이다.
3. `(466)` 나는 모리아티 씨의 호의 덕분에 이 몇 줄을 쓰고 있네.
   - 후보 점수: tension 50 · tenderness 35 · sadness 15
   - 최고 태그: tension
   - 이유: 모리아티가 곁에서 기다리는 상황은 긴장을 낳지만, 편지 장면 전체에서는 왓슨에게 글을 남기는 유대가 대표 태그를 뒷받침한다.
4. `(471)` 다만 그 대가가 내 친구들, 특히 친애하는 왓슨, 자네에게 고통을 주게 될까 봐 걱정이네.
   - 후보 점수: tenderness 60 · sadness 35 · tension 5
   - 최고 태그: tenderness
   - 이유: 왓슨이 겪을 고통을 걱정하는 마음이 친구를 향한 깊은 애정으로 나타난다.
5. `(479)` 그럼 이만, 친애하는 친구여.
   - 후보 점수: tenderness 75 · sadness 20 · nostalgia 5
   - 최고 태그: tenderness
   - 이유: ‘친애하는 친구’라는 직접적인 호칭이 다정한 우정과 애정을 분명히 표현한다.

## scene_0017 · 문장 482~490

- **gems**: sadness
- **tags**: sorrowful
- **확신도**: 93
- **확신도 이유**: 두 사람의 죽음과 시신을 찾을 수 없는 결말, 남겨진 사람에 대한 회고가 장면을 비극적이고 애도하는 정서로 마무리한다.
- **캡션**: A solemn elegy with slow strings, deep cello, and restrained orchestral chords; sorrowful and dignified, mourning the fall of a brilliant detective and his formidable adversary.

**근거 문장**

1. `(483)` 전문가들이 조사한 결과, 두 사람의 육탄전은 그런 상황에서라면 그렇게 끝날 수밖에 없었듯이 서로 뒤엉킨 채 비틀거리며 떨어지는 것으로 끝났다는 데 의심의 여지가 거의 없다.
   - 후보 점수: sadness 70 · tension 25 · power 5
   - 최고 태그: sadness
   - 이유: 두 사람이 함께 추락해 죽음에 이르렀음을 확인하는 추론이 비극적 상실을 드러낸다.
2. `(485)` 그리하여 그 소용돌이치는 물과 들끓는 거품의 무시무시한 가마솥 깊은 곳에, 당대의 가장 위험한 범죄자와 가장 뛰어난 법의 수호자가 영원히 잠들게 되었다.
   - 후보 점수: sadness 80 · wonder 10 · tension 10
   - 최고 태그: sadness
   - 이유: ‘영원히 잠들게 되었다’는 표현이 두 인물의 죽음을 애도하는 비통함을 전한다.
3. `(487)` 일당에 관해서는, 홈즈가 모아 둔 증거가 그들의 조직을 얼마나 철저히 드러냈는지, 그리고 죽은 이의 손이 그들을 얼마나 무겁게 짓눌렀는지 대중도 기억할 것이다.
   - 후보 점수: sadness 55 · power 35 · nostalgia 10
   - 최고 태그: sadness
   - 이유: 홈즈의 업적이 강조되지만, 그를 ‘죽은 이’로 부르며 남겨진 공백을 되새기는 애도가 중심이다.
4. `(489)` 그런데도 이제 내가 그의 행적을 분명히 밝힐 수밖에 없게 된 것은, 분별없는 옹호자들 때문이다.
   - 후보 점수: sadness 50 · tension 30 · power 20
   - 최고 태그: sadness
   - 이유: 고인을 변호하기 위해 다시 기록해야 하는 처지가 애도와 상실의 여운을 이어 간다.
5. `(490)` 그들은 내가 지금까지 알았던 사람 가운데 가장 훌륭하고 가장 현명한 사람이라고 언제까지나 여길 그 사람을 공격함으로써 그자의 명예를 되살리려 했다.
   - 후보 점수: sadness 60 · tenderness 30 · power 10
   - 최고 태그: sadness
   - 이유: 가장 훌륭하고 현명한 친구를 잃었다는 애도와 그를 향한 존경과 애정이 함께 드러난다.
