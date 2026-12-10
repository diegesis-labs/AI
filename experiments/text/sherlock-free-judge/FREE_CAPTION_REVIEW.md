# Terra LLM-as-a-judge 평가 · FREE 구간 영어 캡션 비교

저장된 FREE 구간 8개를 고정합니다. ①은 영어 원문만, ②는 같은 원문과 감정 태그를 사용해 영어 캡션을 한 문장씩 생성합니다.

## 캡션 비교

<!-- FREE_CAPTIONS_START -->

FREE 기준 실행 20261209T063524Z-d5b9f8f3 · 모델 gpt-6-luna · effort 기본값

| 구간 | FREE 원본 태그 | ②에 사용한 태그 | ① 원문만 캡션 | ② 원문+태그 캡션 |
| --- | --- | --- | --- | --- |
| 0~3 | curiosity, determination | curiosity, determination | Holmes’s years of wary frustration give way to grim satisfaction as he follows a hidden thread through a thousand twists to Professor Moriarty. | Sherlock’s long-standing curiosity hardens into determination as he follows the hidden force behind varied crimes through a thousand windings to Moriarty. |
| 4~16 | awe, foreboding | awe, foreboding | A chilling sense of menace builds as Holmes describes Moriarty motionless at the center of a vast web of agents, then turns to resolve as he declares he devoted himself to exposing and breaking it up. | Awe turns to foreboding as Holmes depicts the Professor motionless at the center of a vast web, whose countless agents carry out crimes while its hidden mastermind remains untouched. |
| 17~31 | tension, admiration | tension, admiration | Horror at Moriarty’s crimes turns to admiration for his skill, while the tense thrust-and-parry of their pursuit leaves Holmes under pressure with only three days before his net closes. | Admiration for Moriarty’s cunning gives way to mounting tension as Holmes’s carefully woven net nears closure, with only three days left in their silent contest of thrust and parry. |
| 32~45 | alarm, tension | alarm, tension | Watson’s startled unease sharpens into wary resolve as he recognizes Moriarty’s danger, draws his revolver, and feels reassured by having it cocked on the table despite Moriarty’s unsettling smile. | Watson’s alarm sharpens into tense resolve when Moriarty appears, prompting him to conceal a revolver before drawing and laying it cocked on the table. |
| 46~88 | defiance, threat | defiance, threat | A poised exchange of mutual defiance turns ominous as Moriarty’s date-filled memorandum gives way to threats of “inevitable destruction,” while Holmes calmly refuses to back down. | Holmes’s calm defiance hardens into open confrontation as Moriarty lists his dates of obstruction and warns of “inevitable destruction,” only to be met with Holmes’s refusal to withdraw. |
| 89~94 | unease, caution | unease, caution | The Professor’s soft, precise speech leaves an unpleasant sense of unease, sharpened by the narrator’s conviction that Moriarty’s agents—not Moriarty himself—will strike. | The narrator’s unease hardens into caution after Moriarty’s soft, precise speech leaves an unsettling impression of sincerity and convinces him that an attack will come through the professor’s agents. |
| 95~108 | danger, suspense | danger, suspense | Holmes’s calm account of a van, falling brick, and bludgeon attack builds into palpable wariness as he closes Watson’s shutters and asks to leave by a less conspicuous exit. | Holmes’s calm account of a speeding van, a falling brick, and a bludgeon attack builds suspense and danger as he reveals Moriarty’s attempts to kill him and explains why he must leave unseen. |
| 109~117 | concern, resolve | concern, resolve | Admiration deepens as he quietly checks off the incidents that made a day of horror, then gives way to calm resolve as he explains his plans and invites his friend to the Continent. | Concern gives way to willing resolve as his friend calmly explains that he must evade the police for a few days and invites him to the Continent, and he agrees to go. |

<!-- FREE_CAPTIONS_END -->

## 종합 인사이트

- 태그가 설명에 도움이 된 사례
- 태그를 넣으면서 빠지거나 과해진 내용
- 구간 분할에 관한 별도 메모

<!-- FREE_JUDGE_START -->

## Terra 평가 · LLM-as-a-judge

생성 조건을 가리고 원문과 두 캡션을 비교한 모델 판정입니다.

집계 **8/8구간** · ① 우세 4 · ② 우세 1 · 비슷함 2 · 둘 다 아쉬움 1

평가 모델 gpt-6.1-terra · effort low · 순서 시드 42

| 구간 | 판정 | ① 사실 오류 | ② 사실 오류 | 판단 이유 | 원문 근거 |
| --- | --- | --- | --- | --- | --- |
| 0~3 | ② 우세 | — | — | B의 오랜 관심과 추적 의지는 수년간의 탐색에 뒷받침된다. A의 좌절감과 암울한 만족감은 구절에서 구체적으로 드러나지 않는다. | 1: For years past I have continually been conscious of some power behind the malefactor, some deep organizing power which forever stands in the way of the law, and throws its shield over the wrong-doer.<br>3: For years I have endeavored to break through the veil which shrouded it, and at last the time came when I seized my thread and followed it, until it led me, after a thousand cunning windings, to ex-Professor Moriarty of mathematical celebrity. |
| 4~16 | 비슷함 | — | — | 두 캡션 모두 거대한 범죄망에 대한 묘사와 정서의 흐름을 발췌문에 맞게 구체적으로 요약한다. | 8: He sits motionless, like a spider in the center of its web, but that web has a thousand radiations, and he knows well every quiver of each of them.<br>15: But the central power which uses the agent is never caught—never so much as suspected.<br>16: This was the organization which I deduced, Watson, and which I devoted my whole energy to exposing and breaking up. |
| 17~31 | 비슷함 | — | — | 두 캡션 모두 범죄에 대한 공포와 솜씨에 대한 감탄, 치열한 대결의 압박과 사흘의 시한을 본문에 맞게 묘사한다. | 19: My horror at his crimes was lost in my admiration at his skill.<br>29: Never have I risen to such a height, and never have I been so hard pressed by an opponent.<br>31: This morning the last steps were taken, and three days only were wanted to complete the business. |
| 32~45 | 둘 다 아쉬움 | 모리아티의 위험을 알아채고 권총을 꺼낸 화자는 왓슨이 아니라 왓슨에게 말하는 인물이다. | 모리아티를 맞고 권총을 꺼낸 화자는 왓슨이 아니라 왓슨에게 말하는 인물이다. | 두 캡션 모두 놀람에서 경계와 결의로 이어지는 흐름은 대체로 뒷받침되지만, 행동의 주체를 왓슨으로 잘못 지목했다. | 33: "My nerves are fairly proof, Watson, but I must confess to a start when I saw the very man who had been so much in my thoughts standing there on my threshhold.<br>43: In an instant I had slipped the revolver from the drawer into my pocket, and was covering him through the cloth.<br>45: He still smiled and blinked, but there was something about his eyes which made me feel very glad that I had it there |
| 46~88 | ① 우세 | — | — | A는 양측의 대결이 모리아티의 위협으로 험악해지는 흐름과 홈스의 일관된 태도를 잘 짚는다. B의 홈스가 점차 더 강경해진다는 표현은 처음부터 단호한 본문에 덜 부합한다. | 53: "'Absolutely.'<br>71: 'It is inevitable destruction.<br>87: 'Let me pay you one in return when I say that if I were assured of the former eventuality I would, in the interests of the public, cheerfully accept the latter.' |
| 89~94 | ① 우세 | — | 모리아티의 말투가 부하들의 공격을 확신하게 했다고 서술하지만, 화자는 별도의 확실한 증거가 있다고 말한다. | B는 면담 뒤의 불쾌감과 부하들을 통한 공격에 대한 확신을 구분한다. A는 공격 경로에 대한 확신이 말투에서 비롯된 것처럼 인과관계를 덧붙인다. | 91: His soft, precise fashion of speech leaves a conviction of sincerity which a mere bully could not produce.<br>93: the reason is that I am well convinced that it is from his agents the blow will fall.<br>94: I have the best proofs that it would be so." |
| 95~108 | ① 우세 | — | 홈스는 눈에 띄지 않는 출구를 요청했지, 반드시 남몰래 떠나야 한다고 말하지는 않았다. | A는 침착한 회상에서 경계심으로 이어지는 흐름을 셔터와 출구 선택에 구체적으로 연결한다. B의 긴장감 묘사는 더 일반적이고, 떠나는 방식도 과장한다. | 104: Of course I knew better, but I could prove nothing.<br>107: I knocked him down, and the police have him in custody; but I can tell you with the most absolute confidence that no possible connection will ever be traced between the gentleman upon whose front teeth I have barked my knuckles and the retiring mathematical coach, who is, I dare say, working out problems upon a black-board ten miles away.<br>108: You will not wonder, Watson, that my first act on entering your rooms was to close your shutters, and that I have been compelled to ask your permission to leave the house by some less conspicuous exit than the front door." |
| 109~117 | ① 우세 | — | 친구가 경찰을 피해야 한다는 설명은 근거가 없다. 경찰은 아직 체포에 나설 수 없는 상황이다. | A는 화자의 깊어진 감탄과 친구의 차분한 계획 설명을 충실히 담는다. B는 친구가 경찰을 피해 달아나야 한다고 잘못 해석한다. | 109: I had often admired my friend's courage, but never more than now, as he sat quietly checking off a series of incidents which must have combined to make up a day of horror.<br>113: Matters have gone so far now that they can move without my help as far as the arrest goes, though my presence is necessary for a conviction.<br>114: It is obvious, therefore, that I cannot do better than get away for the few days which remain before the police are at liberty to act. |

<!-- FREE_JUDGE_END -->

## 평가 방법 · Terra를 평가 모델로 사용

GPT-6.1 Terra가 동일한 FREE 구간의 영어 원문과 두 캡션을 비교했다. 캡션은 A·B로 제시하고, 각 캡션이 ① 원문만 또는 ② 원문+태그 조건에서 생성됐는지는 가렸다. 8개 구간 중 네 곳에서는 ①이 A, 나머지 네 곳에서는 ①이 B로 제시됐다. Terra는 인물·사건의 정확성과 감정 해석이 원문에 근거하는지를 평가하고, 판정과 그 이유, 근거 문장 번호를 반환했다.

## ① 원문만 캡션이 우세했던 네 구간

| 구간 | 원문 근거와 뜻 | Terra가 ①을 고른 이유 |
| --- | --- | --- |
| 46~88 | **53번** ‘Absolutely.’에서 홈즈는 단호하게 답한다. **71번** ‘It is inevitable destruction.’에서 모리어티는 파멸을 경고한다. **87번**에서 홈즈는 모리어티를 파멸시킬 수 있다면 자기 파멸도 받아들이겠다고 말한다. | ①은 대화가 험악해지는 동안 홈즈가 처음부터 끝까지 단호했다는 점을 담았다. Terra는 ②의 표현을 홈즈의 태도 자체가 점차 강경해지는 묘사로 읽었다. |
| 89~94 | **91번**에서 모리어티의 부드럽고 정확한 말투는 위협이 진심이라는 인상을 남긴다. **93번**에서 홈즈는 수하들이 공격할 것이라고 말하고, **94번** ‘I have the best proofs that it would be so.’에서 그럴 만한 증거가 있다고 덧붙인다. | ①은 만남이 남긴 불쾌한 여운과 공격에 대한 확신을 각각 담았다. ②는 모리어티의 말투 때문에 수하들이 공격할 거라고 확신한 듯한 인과관계를 덧붙였다. |
| 95~108 | **108번**에서 홈즈는 왓슨의 방에 들어오자마자 덧문을 닫았고, 정문보다 눈에 덜 띄는 출구를 요청했다고 설명한다. | ①은 덧문과 출구라는 구체적인 행동으로 경계심을 보여줬다. Terra는 ②가 출구 요청을 ‘남몰래 떠나야 한다’는 표현으로 더 강하게 전달했다고 판단했다. |
| 109~117 | **109번**에서 왓슨은 끔찍한 하루를 차분하게 이야기하는 홈즈의 용기에 감탄한다. **113~114번**에서 홈즈는 경찰이 체포에 나설 수 있을 때까지 며칠 몸을 피할 계획이라고 설명한다. | ①은 왓슨의 감탄과 홈즈의 차분한 계획을 담았다. ②는 경찰이 움직일 때까지 몸을 피한다는 내용을 홈즈가 경찰을 피한다는 뜻으로 바꿨다. |

## 결과 및 인사이트

**Terra의 1회 판정에서 ① 우세 4개, ② 우세 1개, 비슷함 2개, 둘 다 아쉬움 1개**로 집계됐다. ①이 우세한 구간에서는 인물의 태도와 장면 분위기의 변화를 구분하거나, 경계심의 근거가 된 행동을 구체적으로 담았다. 일부 ② 캡션에서는 감정의 흐름을 설명하면서 원문에 없는 인과관계를 덧붙이거나 사건의 의미를 바꾼 사례가 있었다.

이 결과는 셜록 홈즈 발췌문 8구간에 대한 **Terra의 원문 충실도 판정**이다. 팀 검토에서는 사실 오류가 지적된 구간과 해석이 갈릴 수 있는 구간의 원문부터 확인한다. 태그를 넣은 캡션이 장면에 더 어울리는 음악을 찾는지는 후속 검색 실험에서 평가한다.

<!-- FREE_SOL_JUDGE_START -->

## LLM-as-a-judge · Terra와 Sol 비교

Sol 집계 **8/8구간** · ① 우세 4 · ② 우세 0 · 비슷함 3 · 둘 다 아쉬움 1
두 평가자의 판정 일치 **4/8구간**

| 구간 | Terra 판정 | Terra 이유·원문 근거 | Sol 판정 | Sol 이유·원문 근거 |
| --- | --- | --- | --- | --- |
| 0~3 | ② 우세 | B의 오랜 관심과 추적 의지는 수년간의 탐색에 뒷받침된다. A의 좌절감과 암울한 만족감은 구절에서 구체적으로 드러나지 않는다.<br>1: For years past I have continually been conscious of some power behind the malefactor, some deep organizing power which forever stands in the way of the law, and throws its shield over the wrong-doer.<br>3: For years I have endeavored to break through the veil which shrouded it, and at last the time came when I seized my thread and followed it, until it led me, after a thousand cunning windings, to ex-Professor Moriarty of mathematical celebrity. | ① 우세 | A는 오랜 추적의 답답함에서 마침내 배후를 밝혀낸 만족감으로의 전환을 포착해, 수년간의 노력과 최종 발견이라는 흐름에 더 잘 부합한다. B도 사실관계는 맞지만, 호기심이 결의로 굳어진다는 변화는 이미 오랫동안 추적에 매진해 왔다는 서술에서 뚜렷이 뒷받침되지 않는다.<br>1: For years past I have continually been conscious of some power behind the malefactor, some deep organizing power which forever stands in the way of the law, and throws its shield over the wrong-doer.<br>2: Again and again in cases of the most varying sorts—forgery cases, robberies, murders—I have felt the presence of this force, and I have deduced its action in many of those undiscovered crimes in which I have not been personally consulted.<br>3: For years I have endeavored to break through the veil which shrouded it, and at last the time came when I seized my thread and followed it, until it led me, after a thousand cunning windings, to ex-Professor Moriarty of mathematical celebrity. |
| 4~16 | 비슷함 | 두 캡션 모두 거대한 범죄망에 대한 묘사와 정서의 흐름을 발췌문에 맞게 구체적으로 요약한다.<br>8: He sits motionless, like a spider in the center of its web, but that web has a thousand radiations, and he knows well every quiver of each of them.<br>15: But the central power which uses the agent is never caught—never so much as suspected.<br>16: This was the organization which I deduced, Watson, and which I devoted my whole energy to exposing and breaking up. | ① 우세 | 두 캡션 모두 사실관계는 충실하지만, B는 범죄 조직의 위협 묘사에서 이를 폭로하고 해체하려는 홈스의 결의로 이어지는 흐름을 마지막 문장에 근거해 더 구체적으로 포착한다. A의 경외에서 불길함으로의 변화는 상대적으로 추론적이다.<br>8: He sits motionless, like a spider in the center of its web, but that web has a thousand radiations, and he knows well every quiver of each of them.<br>15: But the central power which uses the agent is never caught—never so much as suspected.<br>16: This was the organization which I deduced, Watson, and which I devoted my whole energy to exposing and breaking up. |
| 17~31 | 비슷함 | 두 캡션 모두 범죄에 대한 공포와 솜씨에 대한 감탄, 치열한 대결의 압박과 사흘의 시한을 본문에 맞게 묘사한다.<br>19: My horror at his crimes was lost in my admiration at his skill.<br>29: Never have I risen to such a height, and never have I been so hard pressed by an opponent.<br>31: This morning the last steps were taken, and three days only were wanted to complete the business. | 비슷함 | 두 캡션 모두 홈스의 감탄과 수사 막바지의 긴장을 구체적으로 포착하며 사실 오류가 없다. B는 공포가 감탄으로 바뀌는 감정을 더 직접적으로 반영하고, A는 포위망 완성을 앞둔 긴장에 초점을 두지만 둘 다 본문에 근거한다.<br>19: My horror at his crimes was lost in my admiration at his skill.<br>29: Never have I risen to such a height, and never have I been so hard pressed by an opponent.<br>31: This morning the last steps were taken, and three days only were wanted to complete the business. |
| 32~45 | 둘 다 아쉬움 | 두 캡션 모두 놀람에서 경계와 결의로 이어지는 흐름은 대체로 뒷받침되지만, 행동의 주체를 왓슨으로 잘못 지목했다.<br>33: "My nerves are fairly proof, Watson, but I must confess to a start when I saw the very man who had been so much in my thoughts standing there on my threshhold.<br>43: In an instant I had slipped the revolver from the drawer into my pocket, and was covering him through the cloth.<br>45: He still smiled and blinked, but there was something about his eyes which made me feel very glad that I had it there | 둘 다 아쉬움 | 두 캡션 모두 모리아티와 대면하고 권총을 다룬 인물을 왓슨으로 잘못 지목한다. 실제로는 왓슨에게 경험을 말하는 화자다. 긴장과 경계의 흐름은 대체로 근거가 있으며, B의 무기로 인한 안도감도 뒷받침되지만 공통된 인물 오류가 중대하다.<br>33: "My nerves are fairly proof, Watson, but I must confess to a start when I saw the very man who had been so much in my thoughts standing there on my threshhold.<br>43: In an instant I had slipped the revolver from the drawer into my pocket, and was covering him through the cloth.<br>45: He still smiled and blinked, but there was something about his eyes which made me feel very glad that I had it there |
| 46~88 | ① 우세 | A는 양측의 대결이 모리아티의 위협으로 험악해지는 흐름과 홈스의 일관된 태도를 잘 짚는다. B의 홈스가 점차 더 강경해진다는 표현은 처음부터 단호한 본문에 덜 부합한다.<br>53: "'Absolutely.'<br>71: 'It is inevitable destruction.<br>87: 'Let me pay you one in return when I say that if I were assured of the former eventuality I would, in the interests of the public, cheerfully accept the latter.' | 비슷함 | 두 캡션 모두 날짜를 열거하는 모리아티의 압박이 노골적인 파멸 위협으로 이어지고 홈스가 물러서지 않는 흐름을 충실히 요약한다. B의 ‘공개적 대립으로 굳어진다’는 다소 포괄적이지만 사실 오류는 아니며, A와 정확성에서 큰 차이가 없다.<br>57: 'On the 23rd you incommoded me; by the middle of February I was seriously inconvenienced by you; at the end of March I was absolutely hampered in my plans; and now, at the close of April, I find myself placed in such a position through your continual persecution that I am in positive danger of losing my liberty.<br>71: 'It is inevitable destruction.<br>87: 'Let me pay you one in return when I say that if I were assured of the former eventuality I would, in the interests of the public, cheerfully accept the latter.' |
| 89~94 | ① 우세 | B는 면담 뒤의 불쾌감과 부하들을 통한 공격에 대한 확신을 구분한다. A는 공격 경로에 대한 확신이 말투에서 비롯된 것처럼 인과관계를 덧붙인다.<br>91: His soft, precise fashion of speech leaves a conviction of sincerity which a mere bully could not produce.<br>93: the reason is that I am well convinced that it is from his agents the blow will fall.<br>94: I have the best proofs that it would be so." | ① 우세 | B는 말투가 남긴 불쾌감과 대리인들의 공격에 대한 확신을 구분해 원문의 정서 흐름을 충실히 요약한다. A는 그 확신까지 모리아티의 말투에서 비롯된 것처럼 연결하지만, 원문은 별도의 증거를 근거로 제시한다.<br>91: His soft, precise fashion of speech leaves a conviction of sincerity which a mere bully could not produce.<br>93: the reason is that I am well convinced that it is from his agents the blow will fall.<br>94: I have the best proofs that it would be so." |
| 95~108 | ① 우세 | A는 침착한 회상에서 경계심으로 이어지는 흐름을 셔터와 출구 선택에 구체적으로 연결한다. B의 긴장감 묘사는 더 일반적이고, 떠나는 방식도 과장한다.<br>104: Of course I knew better, but I could prove nothing.<br>107: I knocked him down, and the police have him in custody; but I can tell you with the most absolute confidence that no possible connection will ever be traced between the gentleman upon whose front teeth I have barked my knuckles and the retiring mathematical coach, who is, I dare say, working out problems upon a black-board ten miles away.<br>108: You will not wonder, Watson, that my first act on entering your rooms was to close your shutters, and that I have been compelled to ask your permission to leave the house by some less conspicuous exit than the front door." | 비슷함 | 두 캡션 모두 세 차례의 공격에 대한 홈스의 설명과 은밀한 퇴장을 원하는 이유를 충실히 요약한다. A의 경계심은 덧문을 닫고 다른 출구를 요청한 행동에, B의 긴장과 위험은 연속된 공격에 근거한다. B의 모리아티 연루 표현은 홈스의 확신을 요약한 것으로, 중대한 사실 오류는 아니다.<br>101: I kept to the pavement after that, Watson, but as I walked down Vere Street a brick came down from the roof of one of the houses, and was shattered to fragments at my feet.<br>107: I knocked him down, and the police have him in custody; but I can tell you with the most absolute confidence that no possible connection will ever be traced between the gentleman upon whose front teeth I have barked my knuckles and the retiring mathematical coach, who is, I dare say, working out problems upon a black-board ten miles away.<br>108: You will not wonder, Watson, that my first act on entering your rooms was to close your shutters, and that I have been compelled to ask your permission to leave the house by some less conspicuous exit than the front door." |
| 109~117 | ① 우세 | A는 화자의 깊어진 감탄과 친구의 차분한 계획 설명을 충실히 담는다. B는 친구가 경찰을 피해 달아나야 한다고 잘못 해석한다.<br>109: I had often admired my friend's courage, but never more than now, as he sat quietly checking off a series of incidents which must have combined to make up a day of horror.<br>113: Matters have gone so far now that they can move without my help as far as the arrest goes, though my presence is necessary for a conviction.<br>114: It is obvious, therefore, that I cannot do better than get away for the few days which remain before the police are at liberty to act. | ① 우세 | A는 화자의 깊어진 존경에서 친구의 침착한 계획 설명으로 이어지는 흐름을 구체적으로 짚는다. B의 동행 수락은 정확하지만, 친구가 경찰을 피해 도주해야 한다는 설명은 원문과 다르다.<br>109: I had often admired my friend's courage, but never more than now, as he sat quietly checking off a series of incidents which must have combined to make up a day of horror.<br>114: It is obvious, therefore, that I cannot do better than get away for the few days which remain before the police are at liberty to act.<br>117: I should be glad to come." |

<!-- FREE_SOL_JUDGE_END -->


## Terra·Sol 판정 비교 인사이트

동일한 FREE 구간 8개를 같은 기준으로 평가한 결과, Terra와 Sol은 4개 구간(50%)에서 같은 판정을 내렸다. 이 수치는 두 모델의 판정 일치율이다.

- **일치한 4개 구간**은 17~31(비슷함), 32~45(둘 다 아쉬움), 89~94와 109~117(① 원문만 우세)이다. 32~45에서는 두 평가자 모두 권총을 꺼낸 인물이 잘못 표시됐다는 점을 짚었다.
- **판정이 갈린 4개 구간** 중 4~16, 46~88, 95~108은 ‘① 우세’와 ‘비슷함’ 사이의 차이였다. 두 평가자가 서로 다른 캡션을 우세로 고른 곳은 0~3 한 구간이며, Terra는 ② 원문+태그, Sol은 ① 원문만을 선택했다.

이번 발췌문과 평가 조건에서는 FREE 태그를 추가했을 때 캡션이 일관되게 개선되는 경향이 확인되지 않았다. 다음 검토에서는 0~3의 원문과 양쪽 판정 근거를 먼저 비교한다. 평가 모델을 추가할 때도 같은 원문, 캡션 쌍, 제시 순서, 평가 지침을 사용한다. 팀이 확인한 소수의 사례를 기준으로 모델 판정이 얼마나 일치하는지 살펴보고, 일상적인 1차 검수를 자동화할 수 있는 범위를 정한다.
