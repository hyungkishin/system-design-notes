# 시스템 설계 온톨로지

[개념 사전](concepts.md)　·　[지표 사전](metrics.md)　·　[장별 해설](../docs/ko/README.md)　·　[검색용 HTML](../docs/ko/index.html)　·　[JSON-LD](graph.jsonld)

**결제 재시도에 같은 키를 붙이면 중복 청구를 막을 수 있을까?**

같은 키를 재사용해도 결제사가 그 키를 보관하는 기간이 지났다면 새 요청으로 처리할 수 있다. 내부적으로도 거래 ID를 조회한 뒤 조건 없이 새 기록을 추가하면 동시 요청 두 건이 모두 반영될 수 있다. 한 건의 승인에 어떤 조건이 필요한지 아래 관계를 따라 확인해 보자.

```mermaid
flowchart TD
    A["응답을 받지 못한 결제"] --> B{"기존 거래 상태를 확인했는가?"}
    B -->|승인 확인| C["거래 ID와 승인 유형의 중복 검사"]
    B -->|미확정| D{"기존 멱등 키를 재사용할 수 있는가?"}
    D -->|보장 기간 안| E["같은 내용으로 제한된 재시도"]
    D -->|보장 불명확| F["재승인 보류 후 거래 대사"]
    E -->|승인 확인| C
    E -->|결과 미확정| F
    C --> G["승인 기록과 주문 상태를 한 번에 반영"]
    F -->|승인 확인| C
```

이 사례는 결제 시도마다 전액 승인을 한 번만 허용한다. 부분 취소는 각각의 처리 ID로 구분한다. [가상 거래 P7의 시간대별 기록](../docs/ko/cases.md#pay)에서 같은 거래가 조회와 웹훅으로 세 번 들어오는 과정을 확인할 수 있다.

## 개념 사이의 관계를 읽는 법

| 출발 개념 | 관계 | 대상 개념 | 판단 근거 |
| --- | --- | --- | --- |
| [재시도](concepts.md#s-retry) | 전제 조건 | [멱등성](concepts.md#s-idem) | 결과를 모르는 작업을 다시 요청해도 한 번만 반영해야 한다. |
| [멱등성](concepts.md#s-idem) | 구현에 활용 | [원자성](concepts.md#s-atomic) | 유일 제약이 있는 처리 이력과 업무 변경을 한 트랜잭션으로 묶는다. |
| [아웃박스](concepts.md#s-outbox) | 단독 보장 불가 | [멱등성](concepts.md#s-idem) | 전송 성공 직후 중단되면 같은 이벤트가 다시 발행될 수 있다. |
| [대사](concepts.md#s-reconcile) | 검증 대상 | [원장](concepts.md#s-ledger) | 외부 거래와 내부 분개를 ID별로 대조한다. 차변과 대변의 합만 보면 중복을 놓칠 수 있다. |

관계에는 **방향과 적용 조건**이 있다. 예를 들어 재시도에 필요한 조건을 찾을 때는 재시도에서 출발한다. 멱등성을 별도로 확인해야 하는 기법을 찾을 때는 멱등성으로 들어오는 관계를 살핀다. 같은 장에 등장한다는 이유만으로 인과관계를 추론하지 않는다.

## 장애에서 출발하기

| 증상 | 개념 | 방법 | 판정 기준 |
| --- | --- | --- | --- |
| [발송 대상 중 일부가 알림을 받지 못했다](../docs/ko/cases.md#notify) | [오프셋](concepts.md#s-offset) | 대상자별 발송 ID와 단계별 처리 기록을 비교한다. | [누락 건수](metrics.md#s-loss)와 [중복 반영 건수](metrics.md#s-dup)를 따로 센다. |
| [연박 중 둘째 날만 예약에 실패했다](../docs/ko/cases.md#booking) | [재고 선점](concepts.md#s-reserve) | 마지막 날짜의 조건부 갱신을 실패시킨다. | [불일치 건수](metrics.md#s-ismatch)가 0이고 이전 날짜도 원상 복구된다. |
| [다음 조회에서 더 오래된 값이 나왔다](../docs/ko/chapters/06.md) | [정족수](concepts.md#s-quorum) | 쓰기 중단 후 읽기에 참여하는 복제본을 바꾼다. | [최신 상태 반영 시간](metrics.md#s-fresh)과 읽은 버전 순서를 확인한다. |
| [문서 변환 속도만 개선됐다](../docs/ko/cases.md#pdf) | [회귀 평가](concepts.md#s-evaluate) | 같은 페이지에서 표와 금액 필드를 대조한다. | [처리 시간](metrics.md#s-p95)과 [필드 일치율](metrics.md#s-exact)을 함께 비교한다. |

## 결제 재시도와 DB 트랜잭션의 관계

1. **승인 요청을 다시 보내는 경우**　[결제 시스템](../docs/ko/chapters/26.md)에서 같은 결제 시도에는 같은 멱등 키를 쓴다. 유효 기간 안에 요청의 금액과 통화도 일치해야 한다.
2. **승인 결과가 두 번 도착한 경우**　[메시지 큐](../docs/ko/chapters/19.md) 사례처럼 처리 이력과 업무 변경을 한 트랜잭션에 저장한다. 같은 거래를 동시에 처리해도 유일 제약에 따라 한 건만 반영된다.
3. **어디까지 보장할 수 있는가**　DB 트랜잭션을 롤백해도 이미 승인한 외부 결제는 취소되지 않는다. [거래 대사](concepts.md#s-reconcile)를 거쳐 추가 승인이나 취소가 필요한지 판단한다.

다음 명령은 두 개념 사이에서 관계의 방향을 따라 가장 짧은 경로 한 개를 찾는다. 단계마다 적용 조건과 근거가 되는 장을 표시한다.

```sh
python3 tools/notes.py path 재시도 원자성
```

이 경우 경로는 **재시도 → 멱등성 → 원자성**이다. 첫 단계는 안전한 재시도의 전제 조건이고 두 번째 단계는 중복 반영을 막는 구현 방법이다. 모든 재시도에 DB 트랜잭션이 필요하다는 결론을 내릴 수는 없다.

## 데이터 구조

[JSON-LD 파일](graph.jsonld)의 각 항목은 고유 ID로 연결된다. 예를 들어 `urn:sdnotes:26`은 영문 노트 26번에 해당하는 결제 시스템이며 `urn:sdnotes:idem`은 멱등성이다. 한국어판의 권·장 번호는 `section`에 별도로 표시한다.

| 시작 유형 | 연결 속성 | 대상 유형 | 의미 |
| --- | --- | --- | --- |
| Chapter / Supplement | covers, seeAlso | Concept, Chapter / Supplement | 학습 주제와 관련 글 |
| Chapter | choices, protects, canFailWith | Option, Invariant, Failure | 대안, 지킬 조건, 실패 사례 |
| Failure | violates, testedBy | Invariant, Check | 위반할 수 있는 조건과 재현 절차 |
| Chapter / Supplement | verifiedBy | Check | 검증 절차와 기대 결과 |
| Check | observes | Metric | 검증할 때 사용할 지표 |
| Relation | subject, predicate, object | Concept, Predicate, Concept | 관계의 출발점, 종류와 도착점 |
| Relation | illustratedBy | Chapter / Supplement | 관계의 적용 조건을 살펴볼 사례 |
| Exercise | seeAlso | Chapter / Supplement | 실습에 필요한 해설 |

개념에 직접 연결된 속성으로 관계를 조회할 수 있다. 예를 들어 `urn:sdnotes:retry`의 `requires` 값은 `urn:sdnotes:idem`이다. 이 관계의 근거는 같은 주어·술어·목적어를 가진 `Relation`에서 확인할 수 있다. `aliases`에는 영어 명칭과 다른 표기를, `keywords`에는 구분이 필요한 관련 검색어를 넣었다. 예를 들어 멱등성은 작업의 성질이고 멱등 키는 그 성질을 구현하는 데 쓰는 식별자다.

`sources`는 영문 학습 노트와 참고 자료를 가리킨다. `reason`은 관계를 설정한 이유다. 본문에서 제시한 가정, 시험 절차와 기대 결과는 운영 실측과 구분한다. 예를 들어 미확정 건수 0건은 특정 시험의 합격 조건이며 실제 결제사의 보장 수준을 뜻하지 않는다.

<a name="maintain"></a>

## 검색과 편집

Python 3.9 이상에서 별도 패키지 설치 없이 실행할 수 있다. 명령은 저장소 최상위 폴더에서 실행한다.

```sh
python3 tools/notes.py query 멱등성
python3 tools/notes.py query quorum
python3 tools/notes.py query "중복 반영 건수"
```

1. [1권](../docs/ko/data/vol1.json), [2권](../docs/ko/data/vol2.json), [실험과 문서 추출](../docs/ko/data/supplement.json)에서 본문을 수정한다.
2. [개념과 관계](../docs/ko/data/ontology.json)의 `bindings`에 관련 개념, 지표, 참고할 장을 지정한다. 관계에는 출발점과 도착점, 관계 유형, 근거, 사례 ID를 함께 적는다.
3. [그림](../docs/ko/data/figures.json)과 [참고 문헌](../docs/ko/data/references.json)의 출처를 확인한다. 목차와 열람 화면은 [생성 도구](../tools/notes.py)와 [HTML 템플릿](../tools/reader.html)에서 관리한다.
4. 아래 명령으로 문서를 다시 만들고 연결 관계와 예제를 검증한다.

```sh
python3 tools/notes.py build
python3 tools/notes.py check
python3 tools/test_notes.py
python3 tools/examples.py
```

Node.js가 설치돼 있으면 `node tools/test_reader.cjs`로 검색과 링크 이동, 한글 입력 중 단축키 동작을 검사할 수 있다. 이 검사는 브라우저의 문서 객체 모델(DOM)을 단순화해 재현하며 화면 배치는 검사하지 않는다.

검사 대상은 장 번호, 개념과 별칭 중복, 누락된 근거와 잘못된 참조, 로컬 링크, 생성 결과의 일치 여부다. 외부 사이트의 접속 여부와 실제 서비스의 처리 성능은 별도로 확인해야 한다.
