# GEMS-MTG 결과

원본: `GEMS-MTG.json`, `GEMS-MTG.captions.json`
장면 22개

## 채점 기준 (모델이 정함)

- **문장 점수**: 문장에 직접 드러난 정서와 사건의 맥락을 근거로 GEMS 9개 차원 중 가장 적합한 후보를 고른다. 점수는 해당 문장이 그 정서를 뒷받침하는 정도를 백분율로 나타내며, 적은 후보의 점수 합은 100이다.
- **확신도**: 장면 전체의 정서적 일관성, 대표 태그와 장면의 핵심 사건·표현의 부합도, 다른 차원으로 해석될 여지를 함께 고려한다. 100에 가까울수록 대표 태그가 장면 전체에 뚜렷하고 대안 해석이 적으며, 낮을수록 혼합 정서나 태그 간 경계가 크다는 뜻이다.

## scene_0001 · 문장 0~11

- **gems**: sadness
- **tags**: sad
- **확신도**: 91
- **확신도 이유**: 기록의 끝과 오래 지속되는 빈자리를 회고하며 무거운 마음을 직접 드러낸다. 애도와 상실의 정서가 일관되어 sadness가 뚜렷하다.
- **캡션**: Somber Victorian orchestral underscore with a restrained solo cello, soft piano, and muted strings, conveying grief, remembrance, and the weight of a final testimony.

**근거 문장**

1. `(0)` 무거운 마음으로 펜을 든다.
   - 후보 점수: sadness 85 · nostalgia 10 · tension 5
   - 최고 태그: sadness
   - 이유: ‘무거운 마음’이 직접적인 슬픔과 비애를 나타낸다. 회고의 분위기도 있지만 문장 자체의 중심은 침잠한 슬픔이다.
2. `(1)` 내 친구 셜록 홈즈 씨를 남다른 사람으로 만들었던 그 비범한 재능을 기록하는 것도 이 글이 마지막이 될 것이다.
   - 후보 점수: sadness 60 · nostalgia 35 · transcendence 5
   - 최고 태그: sadness
   - 이유: 기록이 마지막이라는 말이 이별과 상실을 예고한다. 회고적 정서도 강하지만, 끝을 알리는 비애가 우세하다.
3. `(5)` 두 해가 흘렀어도 좀처럼 메워지지 않는 빈자리를 내 삶에 남긴 그 사건에 대해서는 아무 말도 하지 않으려 했다.
   - 후보 점수: sadness 80 · nostalgia 15 · tension 5
   - 최고 태그: sadness
   - 이유: ‘메워지지 않는 빈자리’와 말하기를 피하려는 태도가 상실의 고통을 직접적으로 뒷받침한다.
4. `(6)` 그러나 최근 제임스 모리아티 대령이 형의 명예를 옹호하며 발표한 편지들 때문에 나는 어쩔 수 없이 다시 펜을 들게 되었고, 일어난 일을 있는 그대로 세상에 밝히는 수밖에 없게 되었다.
   - 후보 점수: sadness 45 · tension 35 · nostalgia 20
   - 최고 태그: sadness
   - 이유: 사건의 진실을 다시 꺼내야 하는 부담이 중심 정서인 비애를 이어 간다. 다만 폭로를 둘러싼 갈등이 긴장감을 보탠다.
5. `(11)` 모리아티 교수와 셜록 홈즈 씨 사이에 실제로 어떤 일이 있었는지 처음으로 밝히는 것은 내가 해야 할 일이다.
   - 후보 점수: sadness 50 · tension 40 · transcendence 10
   - 최고 태그: sadness
   - 이유: 의무감으로 비극적 사건을 공개해야 하는 상황이 회고의 슬픔을 받친다. 아직 밝혀지지 않은 대결의 내용은 긴장도 암시한다.

## scene_0002 · 문장 12~18

- **gems**: nostalgia
- **tags**: melancholic
- **확신도**: 73
- **확신도 이유**: 과거의 가까웠던 관계와 점차 드물어진 만남을 돌아보는 회고가 중심이다. 뚜렷한 비애보다 지나간 친밀함을 되짚는 정서가 두드러진다.
- **캡션**: Melancholic period-drama music with gentle piano, warm strings, and a faintly nostalgic violin melody, evoking friendship changed by time and a surprising reunion.

**근거 문장**

1. `(12)` 기억하는 분들도 있겠지만, 내가 결혼한 뒤 개업의로 일하기 시작하면서 홈즈와 나 사이의 아주 가까웠던 관계는 어느 정도 달라졌다.
   - 후보 점수: nostalgia 65 · sadness 25 · peacefulness 10
   - 최고 태그: nostalgia
   - 이유: 한때의 가까운 관계를 과거형으로 돌아보는 문장이다. 관계의 변화가 아쉽지만 회상의 정서가 중심이다.
2. `(13)` 그는 수사에 동행이 필요할 때면 여전히 이따금 나를 찾아왔지만, 그런 일은 점점 뜸해졌다.
   - 후보 점수: nostalgia 55 · sadness 35 · peacefulness 10
   - 최고 태그: nostalgia
   - 이유: 만남이 점점 드물어졌다는 회고가 지나간 친밀함에 대한 향수를 자아낸다. 그 변화에는 약한 상실감도 있다.
3. `(15)` 그해 겨울부터 1891년 이른 봄까지, 나는 그가 프랑스 정부의 의뢰로 아주 중대한 사건을 맡았다는 소식을 신문에서 보았고, 나르본과 님에서 보낸 그의 짧은 편지 두 통을 받았다.
   - 후보 점수: nostalgia 50 · wonder 25 · tension 25
   - 최고 태그: nostalgia
   - 이유: 계절과 편지를 구체적으로 되짚는 회고가 장면의 향수 어린 분위기에 기여한다. 중대한 사건의 언급은 부차적인 긴장을 보탠다.
4. `(17)` 그러니 4월 24일 저녁, 그가 내 진료실로 걸어 들어오는 것을 보고 나는 꽤 놀랐다.
   - 후보 점수: wonder 40 · nostalgia 35 · tension 25
   - 최고 태그: wonder
   - 이유: 예상 밖의 재회가 놀라움을 불러오지만, 이 문장만으로는 위협이 확정되지 않는다. 장면의 대표 태그와 달리 놀라움의 비중이 가장 크다.
5. `(18)` 그는 평소보다 훨씬 더 창백하고 야위어 보였다.
   - 후보 점수: tension 45 · sadness 35 · nostalgia 20
   - 최고 태그: tension
   - 이유: 창백하고 야윈 모습은 걱정과 불길한 예감을 만든다. 다만 이 장면 전체의 바탕은 과거 관계를 회상하는 정서다.

## scene_0003 · 문장 19~53

- **gems**: tension
- **tags**: dark
- **확신도**: 91
- **확신도 이유**: 추적당하는 처지, 공기총에 대한 두려움, 피 흘리는 손과 은밀한 탈출 부탁이 위협을 구체화한다. 장면의 불안과 위험이 선명하다.
- **캡션**: Tense, shadowy chamber music with low cello pulses, sparse piano notes, and quiet tremolo strings, building a sense of danger inside a lamplit room.

**근거 문장**

1. `(20)` “최근에 좀 쫓기는 처지였거든.
   - 후보 점수: tension 85 · sadness 10 · power 5
   - 최고 태그: tension
   - 이유: ‘쫓기는 처지’가 직접적인 위협과 불안을 나타낸다.
2. `(23)` 홈즈는 벽을 따라 조심스레 돌아가더니 덧문을 탁 닫고 빗장을 단단히 질렀다.
   - 후보 점수: tension 90 · power 5 · peacefulness 5
   - 최고 태그: tension
   - 이유: 조심스러운 움직임과 문을 단단히 잠그는 행동이 임박한 위험에 대한 경계를 드러낸다.
3. `(25)` “음, 그렇다네.”
   - 후보 점수: tension 80 · sadness 10 · peacefulness 10
   - 최고 태그: tension
   - 이유: 두려움을 짧고 단호하게 인정해 대화의 위기감을 높인다.
4. `(38)` 램프 불빛 아래로 그의 손가락 관절 두 군데가 터져서 피가 흐르는 것이 보였다.
   - 후보 점수: tension 85 · sadness 10 · power 5
   - 최고 태그: tension
   - 이유: 피가 흐르는 상처는 이미 벌어진 물리적 충돌을 드러내며 장면의 위협을 강화한다.
5. `(52)` 게다가 창백하고 지친 그의 얼굴은 그의 신경이 극도로 곤두서 있다는 것을 말해 주고 있었다.
   - 후보 점수: tension 80 · sadness 15 · power 5
   - 최고 태그: tension
   - 이유: 신경이 극도로 곤두섰다는 관찰이 장면의 불안을 명시한다.

## scene_0004 · 문장 54~80

- **gems**: tension
- **tags**: dark
- **확신도**: 84
- **확신도 이유**: 모리아티를 범죄 조직의 숨은 중심이자 악마적 인물로 설명하며 위협의 규모를 드러낸다. 설명적 문장이 많아 직접적인 공포보다 불길한 긴장이 중심이다.
- **캡션**: Dark investigative orchestral underscore with brooding low strings, measured piano, and subtle suspenseful motifs, suggesting a hidden criminal mastermind and a widening web of intrigue.

**근거 문장**

1. `(56)` “그래, 바로 그게 이 일의 천재성이자 놀라운 점일세!” 그가 외쳤다.
   - 후보 점수: wonder 40 · tension 35 · power 25
   - 최고 태그: wonder
   - 이유: 감탄과 놀라움이 표면적으로 드러나지만, 그 대상은 범죄자의 은밀한 영향력이다. 장면의 대표 태그인 긴장과는 달리 놀라움이 문장 자체에서 가장 강하다.
2. `(57)` “그자는 런던 구석구석에 스며 있는데, 그 이름을 들어 본 사람은 아무도 없네.
   - 후보 점수: tension 75 · wonder 15 · power 10
   - 최고 태그: tension
   - 이유: 도시 전역에 숨어 영향력을 행사하면서도 알려지지 않았다는 설명이 불길함과 경계심을 만든다.
3. `(60)` 내가 그자를 쓰러뜨릴 수만 있다면, 이 사회를 그자에게서 해방할 수만 있다면, 나는 내 경력이 정점에 이르렀다고 여기고 좀 더 평온한 삶으로 돌아설 각오가 되어 있네.
   - 후보 점수: tension 55 · transcendence 30 · peacefulness 15
   - 최고 태그: tension
   - 이유: 사회를 위협하는 인물을 쓰러뜨려야 한다는 목표가 중심이며, 평온한 삶에 대한 바람은 그 위협이 사라진 뒤를 가리킨다.
4. `(69)` “하지만 그자에게는 더없이 악마적인 기질이 대물림되어 있었네.
   - 후보 점수: tension 85 · power 10 · sadness 5
   - 최고 태그: tension
   - 이유: ‘악마적인 기질’이라는 표현이 인물에 대한 공포와 불길함을 직접 부각한다.
5. `(80)` 그러다 마침내 실마리를 붙잡을 때가 왔지.
   - 후보 점수: tension 60 · wonder 25 · power 15
   - 최고 태그: tension
   - 이유: 숨은 세력의 실마리를 붙잡는 순간이 추적의 긴장을 높인다. 동시에 수수께끼가 풀릴 듯한 기대도 일부 있다.

## scene_0005 · 문장 81~112

- **gems**: tension
- **tags**: dark
- **확신도**: 89
- **확신도 이유**: 거대한 범죄 조직의 작동 방식과 모리아티의 지능, 체포를 앞둔 위험을 구체적으로 설명한다. 악의 규모와 발각 직전의 압박이 한 방향으로 이어진다.
- **캡션**: Cerebral suspense music with a steady low-string pulse, precise plucked notes, and restrained brass accents, evoking a criminal network closing in and a carefully laid trap.

**근거 문장**

1. `(81)` “그자는 범죄계의 나폴레옹일세, 왓슨.
   - 후보 점수: power 45 · tension 45 · wonder 10
   - 최고 태그: power
   - 이유: ‘나폴레옹’이라는 비유가 강력한 지배력을 부각해 power와 긴장을 함께 만든다. 문장 자체에서는 압도적 권력의 이미지가 근소하게 앞선다.
2. `(85)` 그는 거미줄 한가운데 앉은 거미처럼 꼼짝도 하지 않네.
   - 후보 점수: tension 75 · wonder 15 · power 10
   - 최고 태그: tension
   - 이유: 먹잇감을 기다리는 거미의 비유가 은밀한 위협과 불길함을 만든다.
3. `(92)` 그러면 교수에게 말이 전해지고, 일이 계획되어 실행되네.
   - 후보 점수: tension 70 · power 20 · peacefulness 10
   - 최고 태그: tension
   - 이유: 범죄가 조직적으로 계획되고 실행되는 과정을 간결하게 보여 주어 위협을 구체화한다.
4. `(95)` 하지만 하수인을 부리는 중심 세력은 절대 잡히지 않아.
   - 후보 점수: tension 85 · power 10 · sadness 5
   - 최고 태그: tension
   - 이유: 범죄 조직의 중심이 처벌을 피한다는 사실이 무력감과 지속적인 위험을 강조한다.
5. `(112)` 하지만 조금이라도 서둘렀다가는, 알겠나, 마지막 순간에라도 그들이 우리 손을 빠져나갈 수 있네.
   - 후보 점수: tension 85 · power 10 · sadness 5
   - 최고 태그: tension
   - 이유: 마지막 순간의 실패 가능성을 직접 말해 체포 작전의 위태로움을 높인다.

## scene_0006 · 문장 113~122

- **gems**: tension
- **tags**: dramatic
- **확신도**: 94
- **확신도 이유**: 두 지적 강자의 대결이 임박한 성공에서 모리아티의 방문으로 급전환한다. 승부의 절정과 위협이 극적으로 집중되어 있다.
- **캡션**: Dramatic cat-and-mouse score with urgent strings, low orchestral pulses, and a sudden ominous swell, capturing the arrival of a dangerous adversary just before the climax.

**근거 문장**

1. `(115)` 내가 그를 옭아매려고 내딛는 걸음을 하나도 빠짐없이 지켜보고 있었지.
   - 후보 점수: tension 80 · wonder 10 · power 10
   - 최고 태그: tension
   - 이유: 모리아티가 모든 추적 과정을 감시했다는 사실이 포위와 역포위의 긴장을 만든다.
2. `(117)` 분명히 말하지만, 친구, 그 소리 없는 대결을 자세히 기록할 수만 있다면 탐정의 역사에서 가장 눈부신 공방전으로 남을 걸세.
   - 후보 점수: tension 70 · power 20 · wonder 10
   - 최고 태그: tension
   - 이유: ‘대결’과 ‘공방전’이 지속된 위험과 두뇌 싸움을 부각한다.
3. `(119)` 그가 깊숙이 찔러 들어오면, 나는 간발의 차로 한 수 앞서 받아쳤지.
   - 후보 점수: tension 75 · power 20 · wonder 5
   - 최고 태그: tension
   - 이유: ‘간발의 차’로 맞서는 공방의 묘사가 아슬아슬한 긴장을 직접 만든다.
4. `(121)` 이제 사흘만 있으면 일이 마무리되네.
   - 후보 점수: tension 65 · joyful_activation 20 · peacefulness 15
   - 최고 태그: tension
   - 이유: 작전의 결말이 가까워졌지만, 이 장면에서는 성공 직전의 취약함과 압박이 더 강하다.
5. `(122)` 그런데 내가 방에 앉아 그 일을 곰곰이 생각하고 있을 때, 문이 열리더니 모리아티 교수가 내 앞에 서 있었네.
   - 후보 점수: tension 90 · wonder 5 · sadness 5
   - 최고 태그: tension
   - 이유: 위협의 중심인물이 예고 없이 눈앞에 나타나 장면의 긴장을 절정으로 끌어올린다.

## scene_0007 · 문장 123~195

- **gems**: tension
- **tags**: dramatic
- **확신도**: 96
- **확신도 이유**: 모리아티와 홈즈의 대면, 권총과 협박, 파멸을 건 대화가 장면 대부분을 차지한다. 직접적인 대치와 극단적 위협이 매우 일관된다.
- **캡션**: Intense Victorian thriller music with taut strings, restrained percussion, and dark low brass, sustaining a poised but threatening duel of wits between two formidable minds.

**근거 문장**

1. `(124)` 하지만 그토록 내 머릿속을 차지하고 있던 바로 그 사람이 우리 집 문간에 서 있는 것을 보았을 때는 솔직히 흠칫 놀랐네.
   - 후보 점수: tension 80 · wonder 15 · sadness 5
   - 최고 태그: tension
   - 이유: 위험한 적수가 갑작스럽게 나타난 데 대한 놀람이 곧 위협의 긴장으로 이어진다.
2. `(132)` “사실 그가 들어오는 순간 나는 내가 극도로 위험한 처지에 놓였다는 것을 곧바로 알아차렸네.
   - 후보 점수: tension 95 · power 3 · sadness 2
   - 최고 태그: tension
   - 이유: ‘극도로 위험한 처지’라는 직접적인 판단이 긴장을 압도적으로 뒷받침한다.
3. `(146)` 그가 주머니에 손을 쑥 넣었고, 나는 탁자에서 권총을 집어 들었네.
   - 후보 점수: tension 90 · power 8 · wonder 2
   - 최고 태그: tension
   - 이유: 상대의 손동작에 권총으로 대응하는 순간적인 대치가 생사의 긴장을 만든다.
4. `(167)` ‘피할 수 없는 파멸이지.
   - 후보 점수: tension 90 · sadness 8 · power 2
   - 최고 태그: tension
   - 이유: 피할 수 없다는 파멸의 예고가 장면의 위협과 공포를 선명하게 한다.
5. `(182)` ‘당신이 나를 파멸시킬 만큼 영리하다면, 나도 당신에게 똑같이 해 주리라는 걸 명심하시오.’
   - 후보 점수: tension 90 · power 8 · sadness 2
   - 최고 태그: tension
   - 이유: 서로 파멸시키겠다는 직접적인 위협이 대결의 위태로움을 확정한다.

## scene_0008 · 문장 196~213

- **gems**: tension
- **tags**: dark
- **확신도**: 96
- **확신도 이유**: 마차 돌진, 낙하하는 벽돌, 곤봉 습격 등 반복되는 살해 시도가 구체적으로 제시된다. 신체적 위험과 추적의 불길함이 명확하다.
- **캡션**: Brooding pursuit music with restless strings, muted low brass, and intermittent percussive accents, conveying repeated near-misses and an unseen attacker stalking through the city.

**근거 문장**

1. `(199)` 벤팅크 가에서 웰벡 가 교차로로 이어지는 모퉁이를 지날 때, 말 두 마리가 끄는 짐마차 한 대가 맹렬한 속도로 모퉁이를 돌아 번개처럼 내게 달려들었지.
   - 후보 점수: tension 95 · power 3 · wonder 2
   - 최고 태그: tension
   - 이유: 마차가 맹렬한 속도로 달려드는 장면이 목숨을 위협하는 긴박함을 직접 그린다.
2. `(203)` 그런데 비어 가를 걸어 내려가는데 어느 집 지붕에서 벽돌 한 장이 떨어져 내 발치에서 산산조각이 났네.
   - 후보 점수: tension 90 · wonder 5 · sadness 5
   - 최고 태그: tension
   - 이유: 머리 위에서 떨어진 벽돌이 살해 시도로 의심되며 공포와 경계를 높인다.
3. `(208)` 그리고 지금 자네에게 오는 길에 곤봉을 든 불한당에게 습격을 당했지.
   - 후보 점수: tension 90 · power 8 · sadness 2
   - 최고 태그: tension
   - 이유: 곤봉을 든 공격자에게 습격당했다는 사실이 위협을 직접적으로 확정한다.
4. `(211)` 그러니 왓슨, 내가 자네 방에 들어서자마자 덧문부터 닫고, 현관보다 덜 눈에 띄는 출구로 나가게 해 달라고 부탁한 것도 이상하게 여기지 않겠지.”
   - 후보 점수: tension 85 · peacefulness 8 · power 7
   - 최고 태그: tension
   - 이유: 감시를 피하기 위해 출구까지 숨겨야 하는 상황이 지속적인 위협을 보여 준다.
5. `(213)` 그는 끔찍한 하루를 이루었을 일련의 사건들을 앉은 채로 하나하나 차분하게 짚어 나가고 있었다.
   - 후보 점수: tension 75 · sadness 15 · peacefulness 10
   - 최고 태그: tension
   - 이유: ‘끔찍한 하루’의 사건들이 차분히 열거되며, 침착함과 대조되는 위협이 남는다.

## scene_0009 · 문장 214~254

- **gems**: tension
- **tags**: dramatic
- **확신도**: 87
- **확신도 이유**: 안전한 은신과 대륙행 계획을 세우며 위험을 피하려 한다. 탈출 작전의 세부 지시와 적의 추적 가능성이 장면을 긴장감 있게 이끈다.
- **캡션**: Urgent escape score with quick, lightly pulsing strings, nimble piano, and discreet ticking percussion, suggesting a meticulous getaway plan under constant threat.

**근거 문장**

1. `(216)` 자네에게 나는 위험한 손님이 될 수도 있어.
   - 후보 점수: tension 85 · sadness 10 · peacefulness 5
   - 최고 태그: tension
   - 이유: 함께 있는 것만으로 친구를 위험에 빠뜨릴 수 있다는 경고가 위협을 드러낸다.
2. `(220)` 그러니 경찰이 움직일 수 있게 될 때까지 남은 며칠 동안 몸을 피하는 게 상책이라는 건 분명하네.
   - 후보 점수: tension 80 · peacefulness 15 · power 5
   - 최고 태그: tension
   - 이유: 경찰이 움직일 때까지 몸을 피해야 한다는 판단이 위험의 지속성을 보여 준다.
3. `(230)` 자네는 이제 나와 한편이 되어 유럽에서 가장 영리한 악당과 가장 강력한 범죄 조직을 상대로 2인조 승부를 벌이는 셈이니까.
   - 후보 점수: tension 70 · power 25 · adventure 5
   - 최고 태그: tension
   - 이유: 강력한 적과 맞서는 상황이 핵심이어서 위험과 압박이 크다. 동료가 된다는 모험적 기색도 일부 있다.
4. `(233)` 아침에는 하인을 시켜 이륜마차를 부르되, 처음 나타나는 마차도, 두 번째 마차도 잡지 말라고 이르게.
   - 후보 점수: tension 75 · power 15 · peacefulness 10
   - 최고 태그: tension
   - 이유: 누군가 미리 대기시킨 마차를 피해야 하는 세심한 지시가 감시와 함정에 대한 경계를 드러낸다.
5. `(247)` 홈즈는 자기가 머무는 집에 화를 불러올지도 모른다고 생각했고, 그래서 서둘러 떠나려 한다는 것이 분명했다.
   - 후보 점수: tension 85 · sadness 10 · power 5
   - 최고 태그: tension
   - 이유: 위험이 머무는 집까지 번질까 두려워 서둘러 떠난다는 점이 위협을 강조한다.

## scene_0010 · 문장 255~285

- **gems**: tension
- **tags**: dramatic
- **확신도**: 93
- **확신도 이유**: 홈즈가 나타나지 않는 초조함이 기차 출발 직전까지 이어지고, 모리아티가 역까지 쫓아온다. 기다림에서 추격으로 이어지는 긴장 변화가 선명하다.
- **캡션**: Suspenseful railway thriller music with a ticking pulse, rising strings, and a sudden dramatic reveal, capturing anxious waiting, disguise, and a last-second escape.

**근거 문장**

1. `(258)` 이제 걱정거리는 홈즈가 나타나지 않는다는 것뿐이었다.
   - 후보 점수: tension 80 · sadness 15 · wonder 5
   - 최고 태그: tension
   - 이유: 약속한 사람이 나타나지 않는 상황이 불안과 나쁜 예감을 만든다.
2. `(268)` 그가 오지 않는 것은 밤사이 무슨 변을 당했기 때문이 아닐까 하는 생각이 들자 오싹한 두려움이 밀려왔다.
   - 후보 점수: tension 95 · sadness 3 · wonder 2
   - 최고 태그: tension
   - 이유: 친구에게 무슨 일이 생겼을지 모른다는 생각과 ‘오싹한 두려움’이 긴장을 직접 표현한다.
3. `(273)` 나는 걷잡을 수 없이 놀라 고개를 돌렸다.
   - 후보 점수: wonder 45 · tension 45 · joyful_activation 10
   - 최고 태그: wonder
   - 이유: 갑작스러운 목소리에 놀라는 반응이 문장 자체에서 두드러진다. 장면 전체의 추격 긴장과 달리 순간적 놀라움이 근소하게 앞선다.
4. `(280)` “그자들이 우리 뒤를 바짝 쫓고 있다고 생각할 만한 이유가 있거든.
   - 후보 점수: tension 95 · power 3 · wonder 2
   - 최고 태그: tension
   - 이유: 추격자가 바로 뒤에 있다는 판단이 즉각적 위험을 확정한다.
5. `(283)` 뒤를 돌아보니 키 큰 남자 하나가 군중을 사납게 헤치며 다가오면서, 기차를 세우라는 듯 손을 흔들고 있었다.
   - 후보 점수: tension 90 · power 8 · wonder 2
   - 최고 태그: tension
   - 이유: 모리아티가 군중을 헤치며 기차를 뒤쫓는 모습이 추격의 긴박함을 구체화한다.

## scene_0011 · 문장 286~333

- **gems**: tension
- **tags**: dark
- **확신도**: 92
- **확신도 이유**: 하숙방 방화와 특별 열차를 통한 추격 가능성이 드러나며, 두 사람은 적의 다음 수를 계속 계산한다. 탈출의 여유보다 재추격에 대한 경계가 중심이다.
- **캡션**: Dark, propulsive chase music with low strings, restrained percussion, and a persistent rhythmic ostinato, conveying the realization that a brilliant pursuer may still be close behind.

**근거 문장**

1. `(292)` “어젯밤 그자들이 우리 하숙방에 불을 질렀네.
   - 후보 점수: tension 95 · power 3 · sadness 2
   - 최고 태그: tension
   - 이유: 하숙방에 불을 지른 공격이 생명과 안전을 위협하는 폭력으로 제시된다.
2. `(296)` “곤봉 든 놈이 체포된 뒤로 그자들은 내 행방을 완전히 놓친 게 틀림없네.
   - 후보 점수: tension 75 · peacefulness 15 · wonder 10
   - 최고 태그: tension
   - 이유: 적이 행방을 놓쳤다는 안도감은 있지만, 감시와 추격이 계속된다는 맥락이 긴장을 유지한다.
3. `(310)` “이보게 왓슨, 그자가 지적으로 나와 완전히 같은 수준이라고 했을 때 자네는 그 뜻을 제대로 알아듣지 못한 모양이군.
   - 후보 점수: tension 70 · power 25 · wonder 5
   - 최고 태그: tension
   - 이유: 추격자를 동등한 지적 적수로 다시 경고해 위험의 수준을 높인다.
4. `(316)` “특별 열차를 전세 내겠지.”
   - 후보 점수: tension 75 · power 20 · adventure 5
   - 최고 태그: tension
   - 이유: 적이 특별 열차까지 동원해 따라올 것이라는 예상이 추격의 압박을 강화한다.
5. `(330)` “그다음엔 시골길을 가로질러 뉴헤이븐까지 가서, 거기서 디에프로 건너가야지.
   - 후보 점수: tension 65 · adventure 25 · power 10
   - 최고 태그: tension
   - 이유: 여행 경로가 모험적으로 바뀌지만, 목적은 모리아티를 따돌리는 탈출이므로 긴장이 우세하다.

## scene_0012 · 문장 334~346

- **gems**: tension
- **tags**: dramatic
- **확신도**: 91
- **확신도 이유**: 기차를 놓친 사이 추격자가 실제로 도착하고, 두 사람은 몸을 숨긴다. 거의 따라잡힐 뻔한 위기가 장면에 집중되어 있다.
- **캡션**: Dramatic orchestral suspense with fast strings, rumbling low tones, and a brief rush of percussion, evoking a rival train thundering past and danger narrowly avoided.

**근거 문장**

1. `(335)` 내 옷가지를 실은 수하물 칸이 빠르게 멀어지는 것을 여전히 서글프게 바라보고 있는데, 홈즈가 내 소매를 잡아당기며 선로 저편을 가리켰다.
   - 후보 점수: tension 65 · sadness 25 · wonder 10
   - 최고 태그: tension
   - 이유: 짐을 잃는 서글픔보다 추격자가 다가왔다는 신호가 장면의 위기를 이끈다.
2. `(338)` 1분 뒤, 객차 한 량을 단 기관차가 역으로 이어지는 탁 트인 곡선 선로를 따라 질주해 오는 것이 보였다.
   - 후보 점수: tension 85 · power 10 · wonder 5
   - 최고 태그: tension
   - 이유: 기관차가 질주해 오는 모습이 추격이 임박했음을 알린다.
3. `(339)` 우리가 짐 더미 뒤에 몸을 숨기자마자 그 기차는 덜커덩거리며 굉음을 내고 지나갔고, 뜨거운 바람이 우리 얼굴을 후려쳤다.
   - 후보 점수: tension 85 · power 10 · wonder 5
   - 최고 태그: tension
   - 이유: 몸을 숨긴 직후 기차가 굉음을 내며 스쳐 지나가 생생한 위기감을 준다.
4. `(344)` “나를 죽이려 들었을 게 조금도 의심할 여지가 없지.
   - 후보 점수: tension 95 · sadness 3 · power 2
   - 최고 태그: tension
   - 이유: 추격자가 자신을 죽이려 했을 것이라는 판단이 위험을 직접적으로 명시한다.
5. `(346)` 지금 문제는 여기서 좀 이른 점심을 먹을지, 아니면 뉴헤이븐 역 식당에 닿기 전에 굶을 각오를 할지일세.
   - 후보 점수: peacefulness 40 · tension 35 · joyful_activation 25
   - 최고 태그: peacefulness
   - 이유: 위협 직후 식사 문제를 태연하게 농담하듯 말해 긴장을 잠시 풀어 준다. 그래도 장면 전체의 추격 위기는 해소되지 않는다.

## scene_0013 · 문장 347~366

- **gems**: tension
- **tags**: dark
- **확신도**: 85
- **확신도 이유**: 모리아티가 경찰을 피했다는 소식으로 탈출의 성과가 무너지고, 홈즈는 왓슨에게 떠나라고 경고한다. 추격과 복수의 위협이 다시 전면에 나온다.
- **캡션**: Somber suspense score with weary cello, muted strings, and a low unresolved motif, conveying the mastermind's escape and a friend's decision to stay despite the danger.

**근거 문장**

1. `(349)` 홈즈는 전보를 찢어 열어 보더니 쓰라린 욕설을 내뱉으며 벽난로 속에 내던졌다.
   - 후보 점수: tension 65 · sadness 25 · anger 10
   - 최고 태그: tension
   - 이유: 전보의 내용이 좋지 않음을 행동으로 드러내며 다음 위기의 긴장을 만든다.
2. `(351)` “그자가 빠져나갔네!”
   - 후보 점수: tension 80 · sadness 15 · wonder 5
   - 최고 태그: tension
   - 이유: 체포를 피한 적이 다시 자유로워졌다는 소식이 위험을 재점화한다.
3. `(354)` 그자는 경찰을 따돌렸네.
   - 후보 점수: tension 80 · power 15 · sadness 5
   - 최고 태그: tension
   - 이유: 모리아티가 경찰의 포위망을 빠져나갔다는 사실이 추적의 불확실성을 키운다.
4. `(362)` 내가 그자의 성격을 제대로 읽었다면, 그자는 내게 복수하는 데 온 힘을 쏟을 걸세.
   - 후보 점수: tension 90 · sadness 7 · power 3
   - 최고 태그: tension
   - 이유: 복수에 온 힘을 쏟을 것이라는 예측이 직접적인 위협과 불길한 전망을 만든다.
5. `(366)` 우리는 스트라스부르의 식당에 앉아 30분 동안 그 문제로 옥신각신했지만, 그날 밤 우리는 다시 길을 떠나 제네바로 향하고 있었다.
   - 후보 점수: tension 55 · tenderness 25 · adventure 20
   - 최고 태그: tension
   - 이유: 친구를 두고 갈지 다투는 우정이 드러나지만, 복수 위협을 피해 다시 이동하는 긴장이 장면을 지배한다.

## scene_0014 · 문장 367~368

- **gems**: wonder
- **tags**: deep
- **확신도**: 90
- **확신도 이유**: 봄과 겨울의 풍경을 대비해 알프스 여행의 아름다움과 경이로움을 강조한다. 이 두 문장 안에서는 위협보다 자연의 장엄한 모습이 중심이다.
- **캡션**: Expansive, contemplative orchestral music with lyrical strings, gentle woodwinds, and shimmering tones, evoking a beautiful alpine journey from spring-green valleys to snowy passes.

**근거 문장**

1. `(367)` 우리는 즐거운 일주일 동안 론 계곡을 따라 올라갔고, 로이크에서 길을 꺾어 아직 눈이 깊이 쌓인 겜미 고개를 넘은 뒤 인터라켄을 거쳐 마이링겐에 이르렀다.
   - 후보 점수: wonder 55 · peacefulness 30 · joyful_activation 15
   - 최고 태그: wonder
   - 이유: 계곡과 눈 덮인 고개를 지나가는 여정이 아름다운 자연의 규모와 경이로움을 담는다.
2. `(368)` 아래로는 봄의 연초록, 위로는 겨울의 순백이 펼쳐진 아름다운 여행이었다.
   - 후보 점수: wonder 70 · peacefulness 25 · joyful_activation 5
   - 최고 태그: wonder
   - 이유: 봄과 겨울의 색채가 한눈에 펼쳐지는 풍경이 자연의 아름다움과 경이로움을 직접 강조한다.

## scene_0015 · 문장 369~377

- **gems**: tension
- **tags**: dark
- **확신도**: 89
- **확신도 이유**: 아름다운 풍경 속에서도 홈즈는 그림자와 발자국을 의식하고, 낙석조차 적의 공격일 가능성을 살핀다. 경계와 불길한 예감이 이어진다.
- **캡션**: Uneasy mountain suspense music with sparse low strings, distant percussion, and cold sustained tones, placing quiet scenic beauty under the constant threat of pursuit.

**근거 문장**

1. `(369)` 하지만 홈즈가 자신에게 드리운 그림자를 단 한순간도 잊지 않고 있다는 것은 분명했다.
   - 후보 점수: tension 85 · sadness 10 · wonder 5
   - 최고 태그: tension
   - 이유: ‘그림자’를 잊지 않는다는 표현이 위험에 대한 지속적인 경계를 드러낸다.
2. `(371)` 그는 우리가 어디를 걷든 우리 발자국을 뒤쫓는 위험에서 벗어날 수 없다고 굳게 믿고 있었다.
   - 후보 점수: tension 95 · sadness 3 · wonder 2
   - 최고 태그: tension
   - 이유: 어디서든 추적당한다는 믿음이 위험의 지속성과 피할 수 없는 압박을 명시한다.
3. `(373)` 오른쪽 산등성이에서 떨어져 나온 커다란 바위 하나가 요란하게 굴러 내려와 우리 뒤의 호수로 굉음을 내며 떨어졌다.
   - 후보 점수: tension 75 · wonder 20 · power 5
   - 최고 태그: tension
   - 이유: 큰 바위가 뒤로 굴러 떨어지는 사건이 자연 현상일 수도 있지만, 추적 중인 인물에게는 공격의 위협으로 읽힌다.
4. `(374)` 홈즈는 순식간에 산등성이로 뛰어 올라가 높이 솟은 바위 꼭대기에 서서 목을 길게 빼고 사방을 살폈다.
   - 후보 점수: tension 80 · power 15 · wonder 5
   - 최고 태그: tension
   - 이유: 즉시 높은 곳에 올라 사방을 살피는 행동이 매복이나 추적자를 찾는 경계심을 보여 준다.
5. `(377)` 다만 예상했던 일이 그대로 일어나는 것을 보는 사람 같은 표정으로 나를 보며 미소 지었다.
   - 후보 점수: tension 70 · sadness 15 · wonder 15
   - 최고 태그: tension
   - 이유: 예상한 위협이 현실이 된 듯한 표정이 불길함을 남긴다. 미소는 안도보다 체념이나 확신에 가깝다.

## scene_0016 · 문장 378~386

- **gems**: transcendence
- **tags**: inspiring
- **확신도**: 85
- **확신도 이유**: 홈즈가 자신의 삶과 정의를 위한 업적을 돌아보며 담담한 완결과 마지막 영광을 말한다. 죽음의 그림자가 있지만 장면의 중심은 사명과 성취의 고양감이다.
- **캡션**: Noble, quietly uplifting orchestral music with warm strings, restrained horns, and a reflective melodic rise, expressing a life of service, hard-won purpose, and calm resolve.

**근거 문장**

1. `(378)` 그러나 그토록 경계하면서도 그는 결코 침울해하지 않았다.
   - 후보 점수: transcendence 45 · tension 35 · joyful_activation 20
   - 최고 태그: transcendence
   - 이유: 위험 속에서도 침울함에 굴복하지 않는 태도가 장면의 결연한 고양감을 뒷받침한다.
2. `(380)` 그는 사회가 모리아티 교수에게서 해방된다는 보장만 있다면 기꺼이 자신의 경력을 끝내겠다는 말을 몇 번이고 되풀이했다.
   - 후보 점수: transcendence 70 · tension 20 · sadness 10
   - 최고 태그: transcendence
   - 이유: 사회의 안전을 위해 자신의 경력을 희생할 수 있다는 결의가 사명감과 숭고함을 강조한다.
3. `(382)` 오늘 밤 내 기록이 끝난다 해도 나는 담담하게 그것을 돌아볼 수 있을 걸세.
   - 후보 점수: transcendence 65 · sadness 30 · peacefulness 5
   - 최고 태그: transcendence
   - 이유: 죽음을 암시하면서도 자신의 삶을 담담히 받아들이는 태도가 비극을 넘어선 완결감을 준다.
4. `(384)` 천 건이 넘는 사건에서 나는 내 능력을 그릇된 편에 쓴 적이 한 번도 없다고 생각하네.
   - 후보 점수: transcendence 75 · power 15 · sadness 10
   - 최고 태그: transcendence
   - 이유: 자신의 능력을 정의로운 편에 사용해 왔다는 회고가 도덕적 성취와 고양감을 드러낸다.
5. `(386)` 유럽에서 가장 위험하고 유능한 범죄자를 붙잡거나 없애서 내 경력에 마지막 영광을 씌우는 날, 자네의 회고록도 끝을 맺게 될 걸세.”
   - 후보 점수: transcendence 65 · tension 25 · power 10
   - 최고 태그: transcendence
   - 이유: 자신의 경력에 마지막 영광을 더한다는 표현이 사명의 완수와 숭고한 종결을 강조한다.

## scene_0017 · 문장 387~401

- **gems**: tension
- **tags**: horror
- **확신도**: 92
- **확신도 이유**: 라이헨바흐 폭포를 심연과 검은 바위, 울부짖는 물로 묘사해 압도적이고 위협적인 분위기를 만든다. 자연의 경이도 있으나 공포와 불길함이 더 강하다.
- **캡션**: Horrific, overwhelming soundscape with deep drones, dissonant strings, pounding low percussion, and turbulent rushing textures, evoking a vast waterfall and a perilous abyss.

**근거 문장**

1. `(388)` 기꺼이 곱씹고 싶은 이야기는 아니지만, 어떤 세부도 빠뜨리지 않아야 할 의무가 내게 있음을 잘 알고 있다.
   - 후보 점수: sadness 45 · tension 40 · transcendence 15
   - 최고 태그: sadness
   - 이유: 돌이켜 말하기 괴로운 사건이라는 고백에 비애가 담긴다. 그러나 이 장면의 폭포 묘사는 공포를 향해 긴장을 고조한다.
2. `(395)` 그곳은 정말로 무시무시한 곳이었다.
   - 후보 점수: tension 90 · wonder 8 · sadness 2
   - 최고 태그: tension
   - 이유: ‘무시무시한 곳’이라는 직접적인 평가가 공포와 긴장을 명확히 나타낸다.
3. `(396)` 눈 녹은 물로 불어난 급류가 엄청난 심연으로 곤두박질치고, 그 심연에서는 불타는 집에서 피어오르는 연기처럼 물보라가 뭉게뭉게 솟구쳤다.
   - 후보 점수: tension 75 · wonder 20 · power 5
   - 최고 태그: tension
   - 이유: 심연으로 곤두박질치는 급류와 불길을 연상시키는 물보라가 위험하고 불길한 풍경을 만든다.
4. `(398)` 협곡은 아래로 갈수록 좁아지다가, 깊이를 헤아릴 수 없는 구덩이에서 하얗게 거품을 내며 들끓었다.
   - 후보 점수: tension 80 · wonder 15 · power 5
   - 최고 태그: tension
   - 이유: 깊이를 알 수 없는 구덩이와 들끓는 물이 추락과 죽음을 연상시킨다.
5. `(400)` 끝없이 굉음을 내며 쏟아져 내리는 기다란 초록 물줄기와, 끝없이 쉭쉭거리며 솟구치는 두껍게 일렁이는 물보라의 장막이 쉴 새 없이 소용돌이치고 울부짖어 사람을 어지럽게 했다.
   - 후보 점수: tension 75 · wonder 20 · power 5
   - 최고 태그: tension
   - 이유: 울부짖고 소용돌이치는 폭포의 소리와 움직임이 압도적이며 위협적인 공포를 조성한다.

## scene_0018 · 문장 402~415

- **gems**: tension
- **tags**: dramatic
- **확신도**: 83
- **확신도 이유**: 편지로 왓슨을 되돌려 보내는 계략이 밝혀지기 전까지, 둘의 분리와 마지막 모습이 불길하게 이어진다. 이별의 슬픔도 있으나 함정이 다가오는 긴장이 중심이다.
- **캡션**: Tense, poignant orchestral underscore with an urgent violin motif and low cello, building toward a haunting sense of separation as one friend leaves the other beside the falls.

**근거 문장**

1. `(403)` 우리가 돌아서려는데, 스위스 소년 하나가 손에 편지를 들고 그 길을 따라 달려오는 것이 보였다.
   - 후보 점수: tension 60 · wonder 25 · peacefulness 15
   - 최고 태그: tension
   - 이유: 예상치 못한 편지가 여정의 흐름을 바꾸며 불확실성과 긴장을 만든다.
2. `(409)` 외면할 수 없는 호소였다.
   - 후보 점수: tension 50 · tenderness 35 · sadness 15
   - 최고 태그: tension
   - 이유: 편지의 요청이 왓슨을 홈즈에게서 떼어 놓는 계기가 된다. 연민도 있지만 분리로 이어지는 선택의 압박이 장면의 긴장을 만든다.
3. `(411)` 그래도 홈즈를 두고 가는 것이 마음에 걸렸다.
   - 후보 점수: sadness 45 · tension 40 · tenderness 15
   - 최고 태그: sadness
   - 이유: 친구를 두고 떠나는 데서 생기는 염려와 아쉬움이 직접 드러난다. 장면 전체에는 임박한 위험이 깔려 있다.
4. `(413)` 홈즈는 폭포에서 잠시 머물다가 천천히 산을 넘어 로젠라우이로 가겠다고 했고, 나는 저녁에 그곳에서 그와 다시 만나기로 했다.
   - 후보 점수: tension 55 · peacefulness 30 · sadness 15
   - 최고 태그: tension
   - 이유: 헤어져 각자 이동하고 다시 만나기로 한 약속이 불길한 분리를 예고한다.
5. `(415)` 그것이 이 세상에서 내가 본 그의 마지막 모습이었다.
   - 후보 점수: sadness 55 · tension 40 · nostalgia 5
   - 최고 태그: sadness
   - 이유: 마지막 모습이었다는 사실이 비극적 이별을 암시해 슬픔이 강하다. 뒤이은 사건을 예고하는 긴장도 남는다.

## scene_0019 · 문장 416~457

- **gems**: tension
- **tags**: dark
- **확신도**: 95
- **확신도 이유**: 가짜 편지와 사라진 홈즈, 두 줄의 발자국과 무너진 가장자리를 통해 살해 가능성이 드러난다. 공포, 충격, 절망이 연속적으로 고조된다.
- **캡션**: Dark, foreboding mystery music with trembling strings, sparse piano, and ominous low drones, conveying the false message, the vanished detective, and the dreadful clues at the cliff edge.

**근거 문장**

1. `(418)` 기억하건대 그 길을 따라 한 남자가 아주 빠르게 걷고 있었다.
   - 후보 점수: tension 75 · wonder 15 · sadness 10
   - 최고 태그: tension
   - 이유: 빠르게 걷는 정체불명의 남자가 뒤늦게 위협의 단서로 드러날 수 있어 불길함을 만든다.
2. `(424)` 그의 얼굴에 놀란 기색이 스쳤고, 그의 눈썹이 처음 꿈틀하는 순간 내 가슴속 심장이 납덩이처럼 내려앉았다.
   - 후보 점수: tension 90 · sadness 8 · wonder 2
   - 최고 태그: tension
   - 이유: 호텔 주인의 표정과 심장이 내려앉는 반응이 나쁜 소식의 도래를 강하게 예고한다.
3. `(432)` 두려움에 온몸이 저릿한 채로 나는 이미 마을 길을 달려 방금 내려온 오솔길로 향하고 있었다.
   - 후보 점수: tension 95 · power 3 · sadness 2
   - 최고 태그: tension
   - 이유: 온몸을 저리게 하는 두려움과 급히 달려가는 행동이 긴박한 공포를 드러낸다.
4. `(440)` 한쪽은 깎아지른 암벽이고 다른 쪽은 아찔한 낭떠러지인 폭 3피트의 그 오솔길에 남아 있다가 적에게 따라잡힌 것이다.
   - 후보 점수: tension 95 · sadness 3 · wonder 2
   - 최고 태그: tension
   - 이유: 좁은 절벽길에서 적에게 따라잡혔다는 추론이 치명적 위험을 구체화한다.
5. `(453)` 길 끝에서 몇 야드 떨어진 곳의 흙은 온통 파헤쳐져 진창이 되어 있었고, 협곡 가장자리를 두른 나뭇가지와 고사리는 찢기고 짓밟혀 있었다.
   - 후보 점수: tension 90 · sadness 7 · wonder 3
   - 최고 태그: tension
   - 이유: 진창과 짓밟힌 식물이 몸싸움의 흔적을 보여 주며 추락의 공포를 뒷받침한다.

## scene_0020 · 문장 458~464

- **gems**: sadness
- **tags**: melancholic
- **확신도**: 96
- **확신도 이유**: 홈즈가 남긴 담뱃갑과 편지를 통해 마지막 인사를 발견한다. 친구의 부재와 애틋한 기억이 집중되어 슬픔과 애도의 정서가 뚜렷하다.
- **캡션**: Quiet elegiac music for solo cello and soft piano, with a delicate, suspended melody, expressing a final farewell discovered in a cherished personal keepsake.

**근거 문장**

1. `(458)` 그러나 결국 나는 내 친구이자 동지에게서 마지막 인사를 받을 운명이었다.
   - 후보 점수: sadness 85 · nostalgia 10 · tenderness 5
   - 최고 태그: sadness
   - 이유: 친구에게서 받는 ‘마지막 인사’가 이별과 애도를 직접 나타낸다.
2. `(460)` 그 바위 꼭대기에서 무언가 반짝이는 것이 눈에 띄었고, 손을 뻗어 보니 그가 늘 지니고 다니던 은제 담뱃갑이었다.
   - 후보 점수: sadness 65 · nostalgia 25 · wonder 10
   - 최고 태그: sadness
   - 이유: 늘 지니던 물건의 발견이 부재를 실감하게 하며 슬픔을 불러온다.
3. `(462)` 펼쳐 보니 그의 수첩에서 뜯어낸 종이 세 장이었고, 나에게 쓴 것이었다.
   - 후보 점수: sadness 60 · tenderness 25 · nostalgia 15
   - 최고 태그: sadness
   - 이유: 마지막으로 남겨진 편지가 발견되며 이별의 정서가 강해진다. 친구를 향한 애정도 담겨 있다.
4. `(463)` 마치 서재에서 쓴 것처럼 수신인이 정확하게 적혀 있고 필체가 단단하고 또렷했다.
   - 후보 점수: sadness 55 · nostalgia 25 · tenderness 20
   - 최고 태그: sadness
   - 이유: 익숙한 필체가 생생한 친구의 모습을 떠올리게 하지만, 그가 남긴 마지막 글이라는 맥락이 슬픔을 앞세운다.
5. `(464)` 참으로 그다운 일이었다.
   - 후보 점수: nostalgia 40 · sadness 40 · tenderness 20
   - 최고 태그: nostalgia
   - 이유: 홈즈다운 세심함을 회상하는 애정과 향수가 드러난다. 장면의 전체 정서는 마지막 인사를 둘러싼 슬픔이다.

## scene_0021 · 문장 465~481

- **gems**: transcendence
- **tags**: emotional
- **확신도**: 91
- **확신도 이유**: 편지에서 홈즈는 적의 능력을 인정하면서도 사회의 해악을 끊고 친구를 보호하려는 희생을 받아들인다. 비극적이지만 숭고한 결의와 작별이 중심이다.
- **캡션**: Tender, noble farewell music with lyrical strings, gentle piano, and a restrained orchestral swell, balancing affection, sacrifice, and serene acceptance.

**근거 문장**

1. `(467)` 그는 우리 사이에 남은 문제들을 마지막으로 매듭짓기 위해 내 준비가 끝나기를 기다려 주고 있네.
   - 후보 점수: tension 65 · transcendence 25 · sadness 10
   - 최고 태그: tension
   - 이유: 마지막 대결이 기다리고 있다는 사실이 당장의 긴박함을 만든다. 장면 전체의 희생과 결의에 비하면 문장 자체는 긴장이 앞선다.
2. `(469)` 그 이야기를 들으니 내가 그의 능력을 아주 높이 평가했던 것이 틀리지 않았음을 확인하게 되는군.
   - 후보 점수: transcendence 55 · wonder 30 · tension 15
   - 최고 태그: transcendence
   - 이유: 적의 능력을 인정하는 판단이 비범한 대결의 규모와 무게를 부각한다.
3. `(470)` 앞으로 그가 이 사회에 끼칠 해악을 내 손으로 끊어 낼 수 있게 되어 기쁘네.
   - 후보 점수: transcendence 80 · tension 15 · joyful_activation 5
   - 최고 태그: transcendence
   - 이유: 사회에 해를 끼칠 악을 끊겠다는 사명과 그에 대한 기쁨이 숭고한 결의를 드러낸다.
4. `(471)` 다만 그 대가가 내 친구들, 특히 친애하는 왓슨, 자네에게 고통을 주게 될까 봐 걱정이네.
   - 후보 점수: sadness 50 · tenderness 30 · transcendence 20
   - 최고 태그: sadness
   - 이유: 친구에게 고통을 남길까 걱정하는 마음이 슬픔과 애정을 드러낸다. 장면의 큰 흐름은 희생을 받아들이는 숭고한 결의다.
5. `(472)` 하지만 이미 설명했듯이 내 경력은 어차피 고비에 이르렀고, 이보다 더 내게 어울리는 결말은 있을 수 없을 걸세.
   - 후보 점수: transcendence 75 · sadness 20 · peacefulness 5
   - 최고 태그: transcendence
   - 이유: 자신의 결말을 사명에 어울리는 완성으로 받아들이며 비극을 넘어서는 결연함을 보인다.

## scene_0022 · 문장 482~490

- **gems**: sadness
- **tags**: melancholic
- **확신도**: 91
- **확신도 이유**: 두 사람의 죽음과 회수 불가능한 시신, 영원한 잠듦을 전하며 비극적 결말을 맺는다. 홈즈의 명예를 지키려는 회고에는 슬픔과 향수가 함께 있다.
- **캡션**: Solemn tragic orchestral music with slow strings, subdued brass, and a mournful cello line, honoring two lost adversaries and the enduring grief of a vanished friend.

**근거 문장**

1. `(483)` 전문가들이 조사한 결과, 두 사람의 육탄전은 그런 상황에서라면 그렇게 끝날 수밖에 없었듯이 서로 뒤엉킨 채 비틀거리며 떨어지는 것으로 끝났다는 데 의심의 여지가 거의 없다.
   - 후보 점수: sadness 65 · tension 25 · wonder 10
   - 최고 태그: sadness
   - 이유: 두 사람이 함께 추락해 죽음에 이르렀음을 확인하는 문장으로 비극과 상실이 중심이다.
2. `(484)` 시신을 수습하려는 시도는 전혀 가망이 없었다.
   - 후보 점수: sadness 80 · tension 15 · peacefulness 5
   - 최고 태그: sadness
   - 이유: 시신조차 되찾을 수 없다는 사실이 영원한 이별과 상실을 강조한다.
3. `(485)` 그리하여 그 소용돌이치는 물과 들끓는 거품의 무시무시한 가마솥 깊은 곳에, 당대의 가장 위험한 범죄자와 가장 뛰어난 법의 수호자가 영원히 잠들게 되었다.
   - 후보 점수: sadness 70 · tension 20 · transcendence 10
   - 최고 태그: sadness
   - 이유: 두 인물의 죽음과 ‘영원히 잠들게 되었다’는 표현이 장엄하면서도 애도 어린 결말을 만든다.
4. `(487)` 일당에 관해서는, 홈즈가 모아 둔 증거가 그들의 조직을 얼마나 철저히 드러냈는지, 그리고 죽은 이의 손이 그들을 얼마나 무겁게 짓눌렀는지 대중도 기억할 것이다.
   - 후보 점수: transcendence 45 · sadness 40 · power 15
   - 최고 태그: transcendence
   - 이유: 죽은 뒤에도 남은 증거가 정의를 이루었다는 점에서 사명 완수의 고양감이 있다. 하지만 장면의 마지막 정서는 애도에 가깝다.
5. `(490)` 그들은 내가 지금까지 알았던 사람 가운데 가장 훌륭하고 가장 현명한 사람이라고 언제까지나 여길 그 사람을 공격함으로써 그자의 명예를 되살리려 했다.
   - 후보 점수: nostalgia 45 · sadness 40 · transcendence 15
   - 최고 태그: nostalgia
   - 이유: 홈즈에 대한 존경과 변함없는 기억이 회고적 향수를 만든다. 죽은 친구를 변호하는 맥락에서는 슬픔도 강하게 남는다.
