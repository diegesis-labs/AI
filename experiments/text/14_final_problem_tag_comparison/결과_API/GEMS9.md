# GEMS9 결과

원본: `GEMS9.json`, `GEMS9.captions.json`
장면 14개

## 채점 기준 (모델이 정함)

- **문장 점수**: 문장에 직접 드러난 감정 표현과 사건·이미지의 정서적 효과를 근거로 후보 태그별 상대 점수를 매긴다. 점수는 해당 문장이 각 감정을 얼마나 강하게 뒷받침하는지를 뜻하며, 후보 점수의 합은 100이다.
- **확신도**: 장면 안의 정서 흐름과 대표 태그가 얼마나 일관되는지, 그리고 다른 태그가 경쟁하는 정도를 기준으로 0~100점을 매긴다. 장면 전반에 대표 감정이 뚜렷하고 대안 감정이 약할수록 높게, 감정이 섞이거나 전환이 모호할수록 낮게 매긴다.

## scene_0001 · 문장 0~11

- **gems**: sadness
- **tags**: sadness
- **확신도**: 86
- **확신도 이유**: 무거운 마음, 빈자리, 미흡한 기록처럼 상실과 애도의 표현이 장면 전반을 이끈다. 사실을 밝히려는 결의가 일부 섞이지만 회고의 중심 정서는 슬픔이다.
- **캡션**: A somber Victorian orchestral score for a grieving narrator recalling a lost friend: restrained piano and low strings, a slow measured pulse, and a fragile, dignified melody that suggests remembrance and reluctant disclosure.

**근거 문장**

1. `(0)` 무거운 마음으로 펜을 든다.
   - 후보 점수: sadness 85 · tension 10 · nostalgia 5
   - 최고 태그: sadness
   - 이유: ‘무거운 마음’이 직접적으로 슬픔과 비애를 나타낸다. 글을 쓰기 시작하는 행위의 긴장감은 부차적이다.
2. `(1)` 내 친구 셜록 홈즈 씨를 남다른 사람으로 만들었던 그 비범한 재능을 기록하는 것도 이 글이 마지막이 될 것이다.
   - 후보 점수: sadness 60 · nostalgia 30 · transcendence 10
   - 최고 태그: sadness
   - 이유: ‘마지막’이라는 예고가 상실의 정서를 불러오고, 친구를 회고하는 표현에는 향수가 함께 실려 있다.
3. `(5)` 두 해가 흘렀어도 좀처럼 메워지지 않는 빈자리를 내 삶에 남긴 그 사건에 대해서는 아무 말도 하지 않으려 했다.
   - 후보 점수: sadness 75 · nostalgia 20 · tension 5
   - 최고 태그: sadness
   - 이유: 시간이 흘러도 메워지지 않는 빈자리가 상실과 애도를 직접 뒷받침한다. 과거를 돌아보는 향수는 보조 정서다.
4. `(6)` 그러나 최근 제임스 모리아티 대령이 형의 명예를 옹호하며 발표한 편지들 때문에 나는 어쩔 수 없이 다시 펜을 들게 되었고, 일어난 일을 있는 그대로 세상에 밝히는 수밖에 없게 되었다.
   - 후보 점수: tension 45 · sadness 40 · power 15
   - 최고 태그: tension
   - 이유: 원치 않는 폭로를 해야 하는 압박과 사건의 위험한 배경이 긴장을 높인다. 그러나 회고의 상실감도 장면 대표 정서와 연결된다.
5. `(11)` 모리아티 교수와 셜록 홈즈 씨 사이에 실제로 어떤 일이 있었는지 처음으로 밝히는 것은 내가 해야 할 일이다.
   - 후보 점수: power 40 · tension 35 · sadness 25
   - 최고 태그: power
   - 이유: 진실을 밝힐 책임과 단호한 선언이 의지와 결단의 힘을 드러낸다. 슬픈 회고의 맥락 속에서는 대표 태그와 다르지만, 이 문장 자체의 중심은 결의다.

## scene_0002 · 문장 12~53

- **gems**: tension
- **tags**: tension
- **확신도**: 78
- **확신도 이유**: 오랜 관계의 변화와 재회의 놀라움에서 출발해, 홈즈의 쇠약한 모습과 경계 행동으로 위협이 구체화된다. 친밀감과 걱정도 있지만 장면 후반의 긴박감이 우세하다.
- **캡션**: Tense, intimate mystery underscore with muted strings, a quiet ticking pulse, and sparse low piano. Let the music grow subtly uneasy as a weary visitor locks the shutters and reveals that danger is close.

**근거 문장**

1. `(17)` 그러니 4월 24일 저녁, 그가 내 진료실로 걸어 들어오는 것을 보고 나는 꽤 놀랐다.
   - 후보 점수: wonder 45 · tension 35 · nostalgia 20
   - 최고 태그: wonder
   - 이유: 예상하지 못한 방문에 대한 놀라움이 가장 직접적으로 드러난다. 그의 상태와 이후의 행동이 위험을 암시해 긴장도 동반한다.
2. `(18)` 그는 평소보다 훨씬 더 창백하고 야위어 보였다.
   - 후보 점수: tension 55 · sadness 35 · wonder 10
   - 최고 태그: tension
   - 이유: 평소와 다른 쇠약한 모습이 위기나 위험을 암시한다. 창백함과 야윔은 안쓰러움도 불러온다.
3. `(23)` 홈즈는 벽을 따라 조심스레 돌아가더니 덧문을 탁 닫고 빗장을 단단히 질렀다.
   - 후보 점수: tension 85 · fear 0 · power 15
   - 최고 태그: tension
   - 이유: 조심스러운 움직임과 단단히 문을 잠그는 행동은 즉각적인 경계와 위협을 만든다. 위험을 통제하려는 의지도 일부 담겨 있다.
4. `(25)` “음, 그렇다네.”
   - 후보 점수: tension 80 · sadness 10 · peacefulness 10
   - 최고 태그: tension
   - 이유: 두려움이 있느냐는 질문에 짧고 분명하게 긍정하며 위험을 확인한다. 설명되지 않은 위협이 긴장을 키운다.
5. `(38)` 램프 불빛 아래로 그의 손가락 관절 두 군데가 터져서 피가 흐르는 것이 보였다.
   - 후보 점수: tension 70 · sadness 20 · power 10
   - 최고 태그: tension
   - 이유: 피 흘리는 손의 구체적인 흔적이 실제 폭력과 위험을 드러낸다. 부상에 대한 연민은 보조 정서다.

## scene_0003 · 문장 54~122

- **gems**: tension
- **tags**: tension
- **확신도**: 91
- **확신도 이유**: 숨은 범죄 조직의 규모와 모리아티의 위협, 체포 직전의 시한이 점차 제시되어 긴장이 일관되게 고조된다. 홈즈의 자부심과 감탄이 잠시 섞이지만 정서적 중심은 위기감이다.
- **캡션**: A dark, cerebral orchestral build for the revelation of a criminal mastermind: repeating low-string patterns, precise ticking percussion, and slowly gathering brass, conveying an unseen network tightening around two brilliant adversaries.

**근거 문장**

1. `(57)` 그자는 런던 구석구석에 스며 있는데, 그 이름을 들어 본 사람은 아무도 없네.
   - 후보 점수: tension 75 · wonder 15 · sadness 10
   - 최고 태그: tension
   - 이유: 정체를 알 수 없는 인물이 도시 곳곳에 영향력을 미친다는 설명이 은밀한 위협을 만든다. 그 규모에 대한 놀라움이 일부 더해진다.
2. `(62)` 하지만 왓슨, 모리아티 교수 같은 자가 아무 제지도 받지 않고 런던 거리를 활보하고 있다고 생각하면 나는 편히 쉴 수가 없네.
   - 후보 점수: tension 85 · power 10 · sadness 5
   - 최고 태그: tension
   - 이유: 악인이 자유롭게 활동한다는 생각만으로도 쉴 수 없다는 말이 지속적인 불안과 긴장을 직접 표현한다.
3. `(74)` 지난 몇 년 동안 나는 범죄자들 뒤에 어떤 힘이 있다는 것을 줄곧 느껴 왔어.
   - 후보 점수: tension 70 · wonder 20 · power 10
   - 최고 태그: tension
   - 이유: 범죄 뒤에 숨은 정체불명의 힘을 오랫동안 감지했다는 서술이 미스터리와 위협을 쌓는다.
4. `(80)` 그 실을 따라 수없이 교묘하게 굽이진 길을 지나고 나니, 수학자로 명성을 떨친 전직 교수 모리아티에게 닿더군.
   - 후보 점수: tension 65 · wonder 25 · power 10
   - 최고 태그: tension
   - 이유: 숨은 조직을 추적한 끝에 위험한 인물에게 도달하는 과정이 서스펜스를 형성한다. 추적의 복잡성은 놀라움도 보탠다.
5. `(110)` 그러면 교수는 일당의 주요 인물들과 함께 경찰에 넘어가게 되지.
   - 후보 점수: tension 65 · power 25 · joyful_activation 10
   - 최고 태그: tension
   - 이유: 체포가 임박했지만 아직 실행되지 않은 계획이라 결과를 기다리는 긴장이 남는다. 범죄 조직을 제압하려는 성취감은 부차적이다.

## scene_0004 · 문장 123~188

- **gems**: tension
- **tags**: tension
- **확신도**: 96
- **확신도 이유**: 모리아티의 대면 방문부터 무장 대치, 협박과 파멸의 예고까지 장면의 거의 모든 핵심 사건이 직접적인 위협을 강화한다. 대표 정서가 매우 선명하다.
- **캡션**: A taut chamber-orchestral confrontation between detective and criminal mastermind, with clipped string figures, ominous low brass, and restrained percussion. Keep the mood controlled and cold, with brief surges of menace beneath their measured words.

**근거 문장**

1. `(124)` 하지만 그토록 내 머릿속을 차지하고 있던 바로 그 사람이 우리 집 문간에 서 있는 것을 보았을 때는 솔직히 흠칫 놀랐네.
   - 후보 점수: tension 75 · wonder 20 · sadness 5
   - 최고 태그: tension
   - 이유: 위험한 적수가 갑자기 눈앞에 나타나 흠칫 놀라는 장면이 위기감을 만든다.
2. `(132)` 사실 그가 들어오는 순간 나는 내가 극도로 위험한 처지에 놓였다는 것을 곧바로 알아차렸네.
   - 후보 점수: tension 95 · power 5
   - 최고 태그: tension
   - 이유: ‘극도로 위험한 처지’라는 명시적 판단이 위협과 긴장을 강하게 확정한다.
3. `(134)` 나는 눈 깜짝할 사이에 서랍에서 권총을 꺼내 주머니에 넣고, 옷감 너머로 그를 겨누고 있었지.
   - 후보 점수: tension 85 · power 15
   - 최고 태그: tension
   - 이유: 권총을 겨누는 즉각적인 대응이 무장 대치의 위험을 고조시킨다. 홈즈가 주도권을 확보하려는 힘도 일부 드러난다.
4. `(158)` ‘당신만큼 영리한 사람이라면 이 일의 결말이 하나뿐이라는 걸 분명히 알 거요.
   - 후보 점수: tension 90 · power 10
   - 최고 태그: tension
   - 이유: 모리아티가 피할 수 없는 결말을 예고하며 직접 압박한다. 그의 위협적인 권세가 긴장을 뒷받침한다.
5. `(180)` 당신은 나를 피고석에 세우고 싶겠지만, 나는 결코 피고석에 서지 않을 거요.
   - 후보 점수: tension 80 · power 20
   - 최고 태그: tension
   - 이유: 법의 심판을 피하겠다는 단언이 대결의 위험을 분명히 하고, 강한 자신감은 권력감도 드러낸다.

## scene_0005 · 문장 189~213

- **gems**: tension
- **tags**: tension
- **확신도**: 93
- **확신도 이유**: 불쾌한 면담의 여운이 실제 암살 시도와 폭력으로 이어진다. 연속적인 공격과 증거 부족이 긴장을 뚜렷하게 지배한다.
- **캡션**: Urgent suspense music for a detective recounting multiple assassination attempts: a quick, stealthy pulse, agitated strings, and dark percussion, balanced by a calm, resolute undertone that reflects his composure under pressure.

**근거 문장**

1. `(190)` 솔직히 그 일은 내 마음에 불쾌한 여운을 남겼네.
   - 후보 점수: tension 55 · sadness 30 · nostalgia 15
   - 최고 태그: tension
   - 이유: 면담 뒤에도 불쾌한 여운이 남아 위협이 끝나지 않았음을 암시한다. 감정의 잔향에는 불안과 불쾌감이 함께 있다.
2. `(199)` 벤팅크 가에서 웰벡 가 교차로로 이어지는 모퉁이를 지날 때, 말 두 마리가 끄는 짐마차 한 대가 맹렬한 속도로 모퉁이를 돌아 번개처럼 내게 달려들었지.
   - 후보 점수: tension 90 · fear 0 · joyful_activation 10
   - 최고 태그: tension
   - 이유: 맹렬하게 달려드는 마차가 목숨을 위협하는 순간을 빠른 움직임으로 생생하게 만든다.
3. `(200)` 나는 인도로 몸을 날려 간발의 차로 목숨을 건졌네.
   - 후보 점수: tension 85 · joyful_activation 10 · sadness 5
   - 최고 태그: tension
   - 이유: 간발의 차로 목숨을 건진다는 표현이 급박한 위협을 직접 전달한다. 살아남은 안도감은 약하게 동반된다.
4. `(203)` 그런데 비어 가를 걸어 내려가는데 어느 집 지붕에서 벽돌 한 장이 떨어져 내 발치에서 산산조각이 났네.
   - 후보 점수: tension 90 · wonder 5 · sadness 5
   - 최고 태그: tension
   - 이유: 머리 위에서 벽돌이 떨어지는 두 번째 공격이 언제든 생명이 위태로울 수 있다는 긴장을 높인다.
5. `(208)` 그리고 지금 자네에게 오는 길에 곤봉을 든 불한당에게 습격을 당했지.
   - 후보 점수: tension 90 · power 10
   - 최고 태그: tension
   - 이유: 곤봉을 든 사람의 습격이 직접적인 폭력으로 위협을 확인한다. 맞서 싸운 힘은 보조적인 요소다.

## scene_0006 · 문장 214~287

- **gems**: tension
- **tags**: tension
- **확신도**: 88
- **확신도 이유**: 도피 계획과 감시를 피하는 행동, 역에서 홈즈가 나타나지 않는 불안, 모리아티의 추격이 이어져 긴장감이 지속된다. 변장한 홈즈의 등장과 탈출은 놀라움과 안도감을 더한다.
- **캡션**: A nimble, suspenseful Victorian chase cue with pulsing strings and light, rolling percussion, evoking a carefully planned escape through London and a disguised detective boarding a train just ahead of his pursuer.

**근거 문장**

1. `(220)` 그러니 경찰이 움직일 수 있게 될 때까지 남은 며칠 동안 몸을 피하는 게 상책이라는 건 분명하네.
   - 후보 점수: tension 80 · power 10 · peacefulness 10
   - 최고 태그: tension
   - 이유: 경찰이 움직일 때까지 도피해야 한다는 상황이 지속적인 위험을 드러낸다.
2. `(230)` 자네는 이제 나와 한편이 되어 유럽에서 가장 영리한 악당과 가장 강력한 범죄 조직을 상대로 2인조 승부를 벌이는 셈이니까.
   - 후보 점수: tension 65 · power 30 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 거대한 범죄 조직과 맞서는 위험한 동맹이 긴장을 만든다. 대결에 나서는 의지와 규모감은 힘의 감정도 높인다.
3. `(268)` 그가 오지 않는 것은 밤사이 무슨 변을 당했기 때문이 아닐까 하는 생각이 들자 오싹한 두려움이 밀려왔다.
   - 후보 점수: tension 80 · sadness 15 · wonder 5
   - 최고 태그: tension
   - 이유: 친구에게 나쁜 일이 생겼을지 모른다는 생각과 ‘오싹한 두려움’이 불안을 직접 드러낸다.
4. `(275)` 한순간 주름이 펴지고, 턱에 닿을 듯하던 코가 제자리로 물러나고, 튀어나왔던 아랫입술이 들어가며 우물거리던 입이 멈추고, 흐릿하던 눈에 다시 불꽃이 돌아오고, 구부정하던 몸이 쭉 펴졌다.
   - 후보 점수: wonder 65 · tension 25 · joyful_activation 10
   - 최고 태그: wonder
   - 이유: 눈앞에서 변장이 벗겨지는 놀라운 변화가 이 문장의 중심이다. 들키지 않으려는 상황적 긴장은 장면 대표 태그와 달라도 문장에 남아 있다.
5. `(283)` 뒤를 돌아보니 키 큰 남자 하나가 군중을 사납게 헤치며 다가오면서, 기차를 세우라는 듯 손을 흔들고 있었다.
   - 후보 점수: tension 85 · joyful_activation 10 · power 5
   - 최고 태그: tension
   - 이유: 추격자가 역 군중을 헤치며 기차를 세우려는 모습이 탈출의 위기를 마지막까지 끌어올린다.

## scene_0007 · 문장 288~346

- **gems**: tension
- **tags**: tension
- **확신도**: 94
- **확신도 이유**: 하숙방 방화 사실과 모리아티의 재추격 가능성이 드러나며, 열차를 갈아타는 도주와 대면 시 살해 위협까지 이어진다. 전략적 대화도 긴박한 추격의 일부다.
- **캡션**: A brisk pursuit score with driving strings, rhythmic low brass, and train-like percussion, shifting between stealth and sudden bursts of motion as the fugitives evade a relentless enemy across the countryside.

**근거 문장**

1. `(292)` 어젯밤 그자들이 우리 하숙방에 불을 질렀네.
   - 후보 점수: tension 90 · sadness 5 · power 5
   - 최고 태그: tension
   - 이유: 적들이 불을 질렀다는 사실이 위협의 심각성과 추적의 지속성을 직접 드러낸다.
2. `(310)` 이보게 왓슨, 그자가 지적으로 나와 완전히 같은 수준이라고 했을 때 자네는 그 뜻을 제대로 알아듣지 못한 모양이군.
   - 후보 점수: tension 70 · power 20 · wonder 10
   - 최고 태그: tension
   - 이유: 모리아티의 능력을 과소평가하면 안 된다는 경고가 다가올 추격을 예고한다. 상대의 지적 능력에 대한 감탄도 섞여 있다.
3. `(316)` “특별 열차를 전세 내겠지.”
   - 후보 점수: tension 75 · power 15 · wonder 10
   - 최고 태그: tension
   - 이유: 추격자가 특별 열차를 동원할 것이라는 예상이 도망의 긴박함을 높인다.
4. `(320)` 그자는 거기서 우리를 따라잡을 걸세.
   - 후보 점수: tension 95 · sadness 5
   - 최고 태그: tension
   - 이유: 추격자가 곧 따라잡을 것이라는 예측이 직접적이고 강한 위협을 만든다.
5. `(344)` 나를 죽이려 들었을 게 조금도 의심할 여지가 없지.
   - 후보 점수: tension 90 · sadness 5 · power 5
   - 최고 태그: tension
   - 이유: 추격이 단순한 체포가 아니라 살해로 이어질 수 있다는 말이 위협을 극대화한다.

## scene_0008 · 문장 347~366

- **gems**: sadness
- **tags**: sadness
- **확신도**: 78
- **확신도 이유**: 함께 여행하며 버티던 상황이 모리아티의 도주와 복수 위협으로 꺾인다. 왓슨을 돌려보내려는 마음과 끝까지 동행하는 우정이 애틋함을 더한다.
- **캡션**: A subdued, sorrowful orchestral passage with soft piano, lingering strings, and a slow, steady rhythm. The mood carries disappointment at the mastermind’s escape, yet warms with quiet loyalty as the friends choose to continue together.

**근거 문장**

1. `(349)` 홈즈는 전보를 찢어 열어 보더니 쓰라린 욕설을 내뱉으며 벽난로 속에 내던졌다.
   - 후보 점수: sadness 55 · tension 35 · anger 0 · power 10
   - 최고 태그: sadness
   - 이유: 나쁜 소식을 받은 뒤의 쓰라린 반응이 실망과 낙담을 나타낸다. 실패가 새 위험을 부르므로 긴장도 동반된다.
2. `(351)` “그자가 빠져나갔네!”
   - 후보 점수: sadness 55 · tension 40 · power 5
   - 최고 태그: sadness
   - 이유: 오랜 추적 끝에 적이 빠져나갔다는 좌절이 중심이며, 놓친 적이 다시 위협이 된다는 불안도 있다.
3. `(353)` “그자만 빼고 일당은 전부 잡았다는군.
   - 후보 점수: sadness 50 · power 30 · tension 20
   - 최고 태그: sadness
   - 이유: 조직원들은 잡았지만 핵심 인물을 놓쳤다는 불완전한 결과가 실망을 남긴다. 일부 성과와 남은 위험도 함께 드러난다.
4. `(362)` 내가 그자의 성격을 제대로 읽었다면, 그자는 내게 복수하는 데 온 힘을 쏟을 걸세.
   - 후보 점수: tension 70 · sadness 25 · power 5
   - 최고 태그: tension
   - 이유: 모리아티가 복수에 나설 것이라는 전망이 위험을 예고한다. 장면의 낙담과 이별 기운보다 이 문장 자체는 긴장이 강하다.
5. `(365)` 오랜 전우이자 오랜 친구인 사람에게 그런 부탁이 통할 리 없었다.
   - 후보 점수: tenderness 55 · sadness 35 · power 10
   - 최고 태그: tenderness
   - 이유: 오랜 우정과 동료애가 왓슨의 동행을 이끈다. 이 문장의 따뜻함은 대표 태그인 슬픔과 다르지만, 이별과 위험이 배경에 깔려 있다.

## scene_0009 · 문장 367~380

- **gems**: peacefulness
- **tags**: peacefulness
- **확신도**: 70
- **확신도 이유**: 알프스의 계절 풍경과 여행의 아름다움이 고요하고 평온한 정서를 만든다. 홈즈가 위험을 경계하고 있다는 서술이 지속되어 확신도는 다소 낮춘다.
- **캡션**: Serene Alpine travel music with flowing strings, gentle woodwinds, and spacious harmonies, blending springtime warmth with snowy mountain stillness. Keep a faint note of watchfulness beneath the peaceful, expansive landscape.

**근거 문장**

1. `(367)` 우리는 즐거운 일주일 동안 론 계곡을 따라 올라갔고, 로이크에서 길을 꺾어 아직 눈이 깊이 쌓인 겜미 고개를 넘은 뒤 인터라켄을 거쳐 마이링겐에 이르렀다.
   - 후보 점수: peacefulness 55 · joyful_activation 25 · wonder 20
   - 최고 태그: peacefulness
   - 이유: 여행의 흐름과 자연 풍경이 한적한 이동의 감각을 준다. ‘즐거운’ 여행의 활력과 설경의 경이로움도 함께 있다.
2. `(368)` 아래로는 봄의 연초록, 위로는 겨울의 순백이 펼쳐진 아름다운 여행이었다.
   - 후보 점수: wonder 45 · peacefulness 45 · joyful_activation 10
   - 최고 태그: wonder
   - 이유: 봄과 겨울의 대비가 아름다운 장관을 이루어 경이로움을 강하게 뒷받침한다. 장면의 여행 정서는 차분한 평온함으로 이어진다.
3. `(370)` 소박한 알프스 마을에서도, 인적 없는 산길에서도, 재빠르게 사방을 훑는 그의 눈과 스쳐 지나가는 얼굴 하나하나를 날카롭게 살피는 모습을 보면 알 수 있었다.
   - 후보 점수: tension 70 · peacefulness 20 · wonder 10
   - 최고 태그: tension
   - 이유: 홈즈가 주변을 빠르게 살피고 사람들을 경계하는 모습이 위험에 대한 불안을 드러낸다. 자연의 평온함과 대비되는 문장이다.
4. `(371)` 그는 우리가 어디를 걷든 우리 발자국을 뒤쫓는 위험에서 벗어날 수 없다고 굳게 믿고 있었다.
   - 후보 점수: tension 85 · sadness 10 · peacefulness 5
   - 최고 태그: tension
   - 이유: 어디를 가도 추적을 피할 수 없다는 믿음이 평온한 여행 장면을 위협한다. 이 문장의 정서는 장면 대표 태그와 다르다.
5. `(379)` 오히려 그가 그토록 활기에 넘치는 모습은 본 기억이 없을 정도였다.
   - 후보 점수: joyful_activation 65 · power 20 · peacefulness 15
   - 최고 태그: joyful_activation
   - 이유: 평소보다 활기에 넘치는 모습이 역동적인 기쁨과 에너지를 나타낸다. 장면의 자연 풍경이 주는 평온함과는 정서가 다르다.

## scene_0010 · 문장 381~388

- **gems**: transcendence
- **tags**: transcendence
- **확신도**: 72
- **확신도 이유**: 자신의 삶과 업적을 돌아보며 더 큰 사회적 선과 마지막 경력을 말하는 장면이다. 죽음과 기록의 끝을 앞둔 슬픔도 섞이지만, 중심은 개인을 넘어선 목적과 초월적 수용에 있다.
- **캡션**: A reflective, uplifting orchestral theme with warm strings, gentle horns, and a gradual rise toward luminous harmony, expressing a life’s work fulfilled and a calm acceptance of an uncertain final chapter.

**근거 문장**

1. `(381)` “왓슨, 내 삶이 완전히 헛되지는 않았다고 말해도 될 것 같네.” 그가 말했다.
   - 후보 점수: transcendence 55 · sadness 25 · power 20
   - 최고 태그: transcendence
   - 이유: 삶의 의미를 되돌아보는 말이 개인적 성취를 넘어선 관점으로 나아간다. 지난 삶에 대한 차분한 회고와 확신도 담겨 있다.
2. `(382)` “오늘 밤 내 기록이 끝난다 해도 나는 담담하게 그것을 돌아볼 수 있을 걸세.
   - 후보 점수: transcendence 60 · sadness 30 · peacefulness 10
   - 최고 태그: transcendence
   - 이유: 자신의 끝을 담담히 받아들이며 삶을 돌아보는 태도가 초월적 수용을 드러낸다. ‘기록이 끝난다’는 말에는 슬픔도 있다.
3. `(383)` 내가 있었기에 런던의 공기는 조금 더 맑아졌지.
   - 후보 점수: transcendence 55 · power 35 · joyful_activation 10
   - 최고 태그: transcendence
   - 이유: 자신의 활동이 사회 전체를 더 나은 곳으로 만들었다는 믿음이 개인을 넘어선 의미를 강조한다.
4. `(386)` 유럽에서 가장 위험하고 유능한 범죄자를 붙잡거나 없애서 내 경력에 마지막 영광을 씌우는 날, 자네의 회고록도 끝을 맺게 될 걸세.
   - 후보 점수: power 40 · transcendence 40 · tension 20
   - 최고 태그: power
   - 이유: 마지막 임무를 완수하려는 결단과 성취 의지가 힘을 드러낸다. 경력을 넘어선 사회적 목적도 있어 초월 태그와 함께 높은 점수를 받는다.
5. `(388)` 기꺼이 곱씹고 싶은 이야기는 아니지만, 어떤 세부도 빠뜨리지 않아야 할 의무가 내게 있음을 잘 알고 있다.
   - 후보 점수: sadness 45 · power 35 · transcendence 20
   - 최고 태그: sadness
   - 이유: 되새기기 괴로운 일을 기록해야 한다는 부담이 슬픔을 드러낸다. 의무를 다하려는 굳은 태도도 강하게 나타나 장면 대표 태그와 다르다.

## scene_0011 · 문장 389~424

- **gems**: tension
- **tags**: tension
- **확신도**: 84
- **확신도 이유**: 폭포의 압도적이고 위협적인 풍경 속에서 홈즈와 헤어진 뒤, 가짜 편지의 단서가 드러나며 불길함이 구체화된다. 자연의 경이로움과 연민도 있으나 긴장감이 우세하다.
- **캡션**: Ominous atmospheric music for a remote mountain waterfall and an approaching trap: deep sustained strings, distant rumbling percussion, and uneasy high tones beneath the roar and spray of the gorge.

**근거 문장**

1. `(395)` 그곳은 정말로 무시무시한 곳이었다.
   - 후보 점수: tension 80 · wonder 15 · sadness 5
   - 최고 태그: tension
   - 이유: 폭포를 ‘무시무시한 곳’이라고 규정해 위협과 공포를 전면에 내세운다.
2. `(396)` 눈 녹은 물로 불어난 급류가 엄청난 심연으로 곤두박질치고, 그 심연에서는 불타는 집에서 피어오르는 연기처럼 물보라가 뭉게뭉게 솟구쳤다.
   - 후보 점수: wonder 35 · tension 55 · power 10
   - 최고 태그: tension
   - 이유: 거대한 물살과 심연이 위험한 장관을 이루어 긴장을 만든다. 압도적인 자연의 규모에 대한 경이도 함께 나타난다.
3. `(400)` 끝없이 굉음을 내며 쏟아져 내리는 기다란 초록 물줄기와, 끝없이 쉭쉭거리며 솟구치는 두껍게 일렁이는 물보라의 장막이 쉴 새 없이 소용돌이치고 울부짖어 사람을 어지럽게 했다.
   - 후보 점수: tension 50 · wonder 40 · power 10
   - 최고 태그: tension
   - 이유: 끊임없이 소용돌이치고 울부짖는 폭포가 위협적이고 불안정한 감각을 준다. 동시에 장엄한 자연의 경이로움도 강하다.
4. `(414)` 돌아서면서 보니 홈즈는 바위에 등을 기대고 팔짱을 낀 채 쏟아지는 물살을 내려다보고 있었다.
   - 후보 점수: sadness 35 · peacefulness 25 · tension 40
   - 최고 태그: tension
   - 이유: 위험한 폭포 곁에 홀로 남은 홈즈의 모습이 불길한 예감을 만든다. 곧 헤어진다는 쓸쓸함도 함께 깔려 있다.
5. `(424)` 그의 얼굴에 놀란 기색이 스쳤고, 그의 눈썹이 처음 꿈틀하는 순간 내 가슴속 심장이 납덩이처럼 내려앉았다.
   - 후보 점수: tension 75 · sadness 20 · wonder 5
   - 최고 태그: tension
   - 이유: 주인의 표정에서 이상을 알아차리고 심장이 내려앉는 반응이 불길한 긴장을 직접 드러낸다.

## scene_0012 · 문장 425~457

- **gems**: sadness
- **tags**: sadness
- **확신도**: 91
- **확신도 이유**: 속임수를 알아챈 왓슨이 폭포로 되돌아가 홈즈의 흔적과 발자국을 확인하고, 메아리뿐인 부름을 듣는다. 급박한 불안에서 친구를 잃었을지 모른다는 슬픔으로 정서가 모인다.
- **캡션**: A bleak grief-stricken score with isolated piano notes, trembling strings, and low, spacious drones, accompanying a desperate search along a dangerous path and the discovery of signs that no one returned.

**근거 문장**

1. `(432)` 두려움에 온몸이 저릿한 채로 나는 이미 마을 길을 달려 방금 내려온 오솔길로 향하고 있었다.
   - 후보 점수: tension 70 · sadness 25 · joyful_activation 5
   - 최고 태그: tension
   - 이유: 속임수와 위험을 깨달은 직후 두려움에 사로잡혀 달려가는 행동이 긴박함을 드러낸다. 친구를 잃을지 모른다는 슬픔도 배경에 있다.
2. `(435)` 홈즈의 등산 지팡이는 내가 그를 두고 떠난 그 바위에 여전히 기대어 있었다.
   - 후보 점수: sadness 55 · tension 40 · nostalgia 5
   - 최고 태그: sadness
   - 이유: 지팡이만 남아 있고 홈즈는 보이지 않는 상황이 상실을 예감하게 한다. 무슨 일이 있었는지 모르는 불안도 크다.
3. `(438)` 나를 오싹하게 하고 속을 메스껍게 한 것은 바로 그 등산 지팡이였다.
   - 후보 점수: tension 55 · sadness 40 · wonder 5
   - 최고 태그: tension
   - 이유: 지팡이가 끔찍한 사건의 증거일 수 있다는 깨달음이 공포를 낳는다. 그 의미를 알아차리며 슬픔도 깊어진다.
4. `(451)` 오솔길 저쪽 끝을 따라 두 줄의 발자국이 또렷이 찍혀 있었는데, 둘 다 나에게서 멀어지는 방향이었다.
   - 후보 점수: tension 55 · sadness 40 · wonder 5
   - 최고 태그: tension
   - 이유: 돌아온 발자국이 없다는 사실을 암시하는 흔적이 사건의 결말을 추리하게 하며 불안을 키운다. 친구의 생사가 위태롭다는 슬픔도 크다.
5. `(457)` 그러나 내 귀에 되돌아온 것은 폭포가 내지르는, 반쯤은 사람의 외침 같은 그 소리뿐이었다.
   - 후보 점수: sadness 65 · tension 25 · wonder 10
   - 최고 태그: sadness
   - 이유: 도움을 청해도 친구의 응답 대신 폭포 소리만 돌아온다는 점이 고립과 상실감을 강하게 만든다.

## scene_0013 · 문장 458~481

- **gems**: sadness
- **tags**: sadness
- **확신도**: 88
- **확신도 이유**: 마지막 인사와 유서 형식의 편지에서 홈즈의 희생, 친구에 대한 염려, 경력의 끝이 드러난다. 그의 결단에는 숭고함이 있지만 이 장면의 정서적 중심은 이별과 슬픔이다.
- **캡션**: A solemn farewell theme for a final letter from a trusted friend: tender piano and restrained strings, noble but sorrowful, slowly building into a quiet expression of courage, sacrifice, and enduring affection.

**근거 문장**

1. `(462)` 펼쳐 보니 그의 수첩에서 뜯어낸 종이 세 장이었고, 나에게 쓴 것이었다.
   - 후보 점수: sadness 55 · tenderness 30 · wonder 15
   - 최고 태그: sadness
   - 이유: 친구가 남긴 마지막 글임을 깨닫는 순간이 상실감을 불러온다. 왓슨에게 보낸 편지라는 점에는 다정함이 담긴다.
2. `(466)` 나는 모리아티 씨의 호의 덕분에 이 몇 줄을 쓰고 있네.
   - 후보 점수: tension 55 · sadness 35 · wonder 10
   - 최고 태그: tension
   - 이유: 적과 마주한 상황에서 편지를 쓴다는 사실이 임박한 위험을 암시한다. 작별을 준비하는 맥락의 슬픔도 함께 있으나, 이 문장 자체는 긴장이 더 강하다.
3. `(470)` 앞으로 그가 이 사회에 끼칠 해악을 내 손으로 끊어 낼 수 있게 되어 기쁘네.
   - 후보 점수: transcendence 45 · power 40 · sadness 15
   - 최고 태그: transcendence
   - 이유: 자신의 행동으로 사회의 해악을 끊겠다는 더 큰 목적이 드러난다. 결단과 실행 의지는 힘을 보태며, 장면의 이별 정서와는 다르다.
4. `(471)` 다만 그 대가가 내 친구들, 특히 친애하는 왓슨, 자네에게 고통을 주게 될까 봐 걱정이네.
   - 후보 점수: tenderness 45 · sadness 45 · tension 10
   - 최고 태그: tenderness
   - 이유: 친구가 겪을 고통을 걱정하는 마음에서 애정과 배려가 드러난다. 이별과 희생을 앞둔 슬픔도 같은 무게로 담겨 있다.
5. `(472)` 하지만 이미 설명했듯이 내 경력은 어차피 고비에 이르렀고, 이보다 더 내게 어울리는 결말은 있을 수 없을 걸세.
   - 후보 점수: transcendence 50 · sadness 35 · peacefulness 15
   - 최고 태그: transcendence
   - 이유: 자신의 결말을 받아들이고 삶의 의미 속에 놓는 태도가 초월적 수용을 나타낸다. 경력의 끝과 작별에는 슬픔이 함께한다.

## scene_0014 · 문장 482~490

- **gems**: sadness
- **tags**: sadness
- **확신도**: 91
- **확신도 이유**: 두 사람의 죽음과 시신을 찾을 수 없는 상황을 서술하며 비극적 결말을 확정한다. 이후 홈즈의 업적을 기억하고 옹호하는 문장이 이어지지만, 장면은 애도와 상실의 정서가 중심이다.
- **캡션**: An elegiac closing orchestral passage with mournful strings, soft brass, and a slow, dignified cadence, honoring the fallen detective while giving the story a grave sense of finality and remembered justice.

**근거 문장**

1. `(483)` 전문가들이 조사한 결과, 두 사람의 육탄전은 그런 상황에서라면 그렇게 끝날 수밖에 없었듯이 서로 뒤엉킨 채 비틀거리며 떨어지는 것으로 끝났다는 데 의심의 여지가 거의 없다.
   - 후보 점수: sadness 65 · tension 30 · wonder 5
   - 최고 태그: sadness
   - 이유: 두 사람이 함께 추락해 죽음에 이르렀음을 확인하는 비극적 결말이다. 육탄전의 장면에는 긴박함도 남아 있다.
2. `(485)` 그리하여 그 소용돌이치는 물과 들끓는 거품의 무시무시한 가마솥 깊은 곳에, 당대의 가장 위험한 범죄자와 가장 뛰어난 법의 수호자가 영원히 잠들게 되었다.
   - 후보 점수: sadness 75 · transcendence 20 · wonder 5
   - 최고 태그: sadness
   - 이유: 두 인물이 영원히 잠들었다는 표현이 죽음과 상실을 애도한다. 영원성의 비유가 초월적 느낌을 일부 더한다.
3. `(487)` 일당에 관해서는, 홈즈가 모아 둔 증거가 그들의 조직을 얼마나 철저히 드러냈는지, 그리고 죽은 이의 손이 그들을 얼마나 무겁게 짓눌렀는지 대중도 기억할 것이다.
   - 후보 점수: power 45 · sadness 35 · transcendence 20
   - 최고 태그: power
   - 이유: 죽은 뒤에도 홈즈가 남긴 증거가 범죄 조직을 무너뜨리는 힘을 발휘한다. 업적의 영향력은 강하지만, 장면 전체는 그의 죽음을 애도한다.
4. `(489)` 그런데도 이제 내가 그의 행적을 분명히 밝힐 수밖에 없게 된 것은, 분별없는 옹호자들 때문이다.
   - 후보 점수: sadness 50 · tension 30 · power 20
   - 최고 태그: sadness
   - 이유: 죽은 친구의 명예를 위해 다시 글을 써야 하는 사정이 애도와 의무감을 이어 간다. 공개적인 논쟁의 긴장도 부차적으로 존재한다.
5. `(490)` 그들은 내가 지금까지 알았던 사람 가운데 가장 훌륭하고 가장 현명한 사람이라고 언제까지나 여길 그 사람을 공격함으로써 그자의 명예를 되살리려 했다.
   - 후보 점수: sadness 55 · tenderness 30 · power 15
   - 최고 태그: sadness
   - 이유: 세상을 떠난 친구를 향한 변함없는 존경과 그를 공격하는 이들에 대한 아픔이 함께 드러난다. 친구를 향한 애정도 뚜렷하다.
