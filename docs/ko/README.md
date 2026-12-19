# 대규모 시스템 설계와 문서 추출

『가상 면접 사례로 배우는 대규모 시스템 설계 기초』 1·2권  |  2026-12-19

1권 16장과 2권 13장을 한국어판 순서로 정리했다. 영문 저장소의 01–15는 1권 1–15장에, 16–28은 2권 1–13장에 해당한다. 1권 16장에는 별도의 복습 과제를 넣었다.

각 장의 질문과 검증 방법은 원문을 바탕으로 새로 구성했다. 실험 수치는 공유 자료에 기록된 결과이며 직접 재측정한 값은 아니다. 계산 예시는 전제를 함께 표시했다.

[검색용 HTML](./index.html)을 내려받아 열면 본문을 검색하고 관련 장으로 이동할 수 있다.

## 목차

### 1권 · 기초와 사례

- [1권 01장　사용자 수에 따른 규모 확장성](#s-01)　·　[저장소 01](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/01.%20Scaling/Readme.md)
- [1권 02장　개략적인 규모 추정](#s-02)　·　[저장소 02](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/02.%20Back%20Of%20the%20Envelope%20Estimation/Readme.md)
- [1권 03장　시스템 설계 면접 공략법](#s-03)　·　[저장소 03](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/03.%20System%20Design%20Framework/Readme.md)
- [1권 04장　처리율 제한 장치의 설계](#s-04)　·　[저장소 04](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/04.%20Rate%20Limiter/Readme.md)
- [1권 05장　안정 해시 설계](#s-05)　·　[저장소 05](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/05.%20Consistent%20Hashing/Readme.md)
- [1권 06장　키-값 저장소 설계](#s-06)　·　[저장소 06](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/06.%20Key-Value%20Store/Readme.md)
- [1권 07장　분산 시스템을 위한 유일 ID 생성기 설계](#s-07)　·　[저장소 07](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/07.%20Unique-Id%20Generator/Readme.md)
- [1권 08장　URL 단축기 설계](#s-08)　·　[저장소 08](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/08.%20URL%20Shortener/Readme.md)
- [1권 09장　웹 크롤러 설계](#s-09)　·　[저장소 09](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/09.%20Web%20Crawler/Readme.md)
- [1권 10장　알림 시스템 설계](#s-10)　·　[저장소 10](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/10.%20Notification%20System/Readme.md)
- [1권 11장　뉴스 피드 시스템 설계](#s-11)　·　[저장소 11](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/11.%20News%20Feed%20System/Readme.md)
- [1권 12장　채팅 시스템 설계](#s-12)　·　[저장소 12](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/12.%20Chat%20System/Readme.md)
- [1권 13장　검색어 자동완성 시스템](#s-13)　·　[저장소 13](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/13.%20Search%20Autocomplete/Readme.md)
- [1권 14장　유튜브 설계](#s-14)　·　[저장소 14](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/14.%20Youtube/Readme.md)
- [1권 15장　구글 드라이브 설계](#s-15)　·　[저장소 15](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/15.%20Google%20Drive/Readme.md)
- [1권 16장　배움은 계속된다](#s-end)

### 2권 · 응용 설계

- [2권 01장　근접성 서비스](#s-16)　·　[저장소 16](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/16.%20Proximity%20Service/Readme.md)
- [2권 02장　주변 친구](#s-17)　·　[저장소 17](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/17.%20Nearby%20Friends/README.md)
- [2권 03장　구글 맵](#s-18)　·　[저장소 18](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/18.%20Google%20Maps/README.md)
- [2권 04장　분산 메시지 큐](#s-19)　·　[저장소 19](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/19.%20Distributed%20Message%20Queue/README.md)
- [2권 05장　지표 모니터링 및 경보 시스템](#s-20)　·　[저장소 20](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/20.%20Metrics%20Monitoring%20and%20Alerting%20System/README.md)
- [2권 06장　광고 클릭 이벤트 집계](#s-21)　·　[저장소 21](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/21.%20Ad%20Click%20Event%20Aggregation/README.md)
- [2권 07장　호텔 예약 시스템](#s-22)　·　[저장소 22](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/22.%20Hotel%20Reservation%20System/README.md)
- [2권 08장　분산 이메일 서비스](#s-23)　·　[저장소 23](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/23.%20Distributed%20Email%20Service/README.md)
- [2권 09장　S3와 유사한 객체 저장소](#s-24)　·　[저장소 24](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/24.%20S3-like%20Object%20Storage/README.md)
- [2권 10장　실시간 게임 순위표](#s-25)　·　[저장소 25](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/25.%20Real-time%20Gaming%20Leaderboard/README.md)
- [2권 11장　결제 시스템](#s-26)　·　[저장소 26](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/26.%20Payment%20System/README.md)
- [2권 12장　전자 지갑](#s-27)　·　[저장소 27](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/27.%20%20Digital%20Wallet/README.md)
- [2권 13장　증권 거래소](#s-28)　·　[저장소 28](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/28.%20Stock%20Exchange/README.md)

### 심화 · 실험과 운영

- [운영 01　로드 밸런서도 단일 장애점이 될 수 있다](#s-lb)
- [실험 02　메모리 접근 패턴과 포인터 추적](#s-p1)
- [실험 03　경합과 캐시 라인 공유](#s-p2)
- [실험 04　쓰기 완료와 디스크 내구성](#s-p3)
- [실험 05　네트워크 왕복과 일괄 조회](#s-p4)
- [실험 06　‘초당 100건’의 다섯 가지 판정](#s-rate)
- [실험 07　유튜브의 작업 분할과 전송 비용](#s-video)
- [실험 08　구글 드라이브의 변경 블록과 버전 관리](#s-drive)

### 문서 추출 · OCR

- [OCR 01　PDF 추출과 OCR 도구 선택](#s-ocr)
- [OCR 02　OpenDataLoader PDF](#s-odl)
- [OCR 03　Tesseract OCR](#s-tess)
- [OCR 04　Chandra OCR](#s-cha)
- [OCR 05　같은 문서로 세 도구 비교하기](#s-eval)

## 1권 · 기초와 사례 본문

<a id="s-01"></a>

### 1권 01장　사용자 수에 따른 규모 확장성

**웹 서버를 두 배로 늘려도 장애가 그대로인 이유는 무엇인가?**

**설계**　요청이 DNS와 로드 밸런서(LB)를 거쳐 애플리케이션, 캐시, DB에 도달하는 순서를 그린다. 세션을 외부로 분리하면 앱 서버를 교체하기 쉽다. 읽기 복제본은 쓰기 직후 최신값이 필요한 경로와 분리한다.

**검증**　로드 밸런서와 세션 저장소도 단일 장애점(SPOF)이 될 수 있다. 피크에 가용 영역 하나를 제외하고 잔여 처리량, 연결 재수립 시간, 오류율을 측정한다.

함께 보기　[로드 밸런서도 단일 장애점이 될 수 있다](#s-lb) · [개략적인 규모 추정](#s-02) · [지표 모니터링 및 경보 시스템](#s-20)

출처　[GitHub 01 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/01.%20Scaling/Readme.md)

<a id="s-02"></a>

### 1권 02장　개략적인 규모 추정

**평균 요청량으로 서버 수를 정하면 무엇을 놓치는가?**

**설계**　DAU 100만 명이 하루 20회 요청한다고 가정하면 일 2천만 건, 평균 약 231 QPS다. 피크를 5배로 잡으면 약 1,157 QPS다. 요청마다 2 kB를 저장하면 복제 전 하루 40 GB가 쌓인다. 모두 10진 단위 예시다.

**검증**　평균·피크·재시도율을 분리한다. 지연은 CPU 시간, 디스크 동기화, 직렬 네트워크 왕복으로 나눠 본다. 단일 연산 수치를 요청 전체 지연에 그대로 대입할 수 없다.

함께 보기　[메모리 접근 패턴과 포인터 추적](#s-p1) · [경합과 캐시 라인 공유](#s-p2) · [쓰기 완료와 디스크 내구성](#s-p3) · [네트워크 왕복과 일괄 조회](#s-p4) · [지표 모니터링 및 경보 시스템](#s-20)

출처　[GitHub 02 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/02.%20Back%20Of%20the%20Envelope%20Estimation/Readme.md)

<a id="s-03"></a>

### 1권 03장　시스템 설계 면접 공략법

**45분 안에 어느 부분까지 설계할 것인가?**

**설계**　예시로 요구사항 5분, 개략 설계 12분, 핵심 쟁점 23분, 정리 5분을 쓴다. 기능 범위와 지연·유실 허용치를 합의한 뒤 쓰기 한 건과 읽기 한 건을 따라 API, 저장소, 비동기 작업을 설명한다.

**검증**　장애를 하나 가정하고 어떤 상태가 남는지 말한다. 면접 마지막에는 선택한 대안의 포기 비용과, 판단을 바꿀 지표를 한 가지씩 제시한다.

함께 보기　[개략적인 규모 추정](#s-02) · [알림 시스템 설계](#s-10) · [결제 시스템](#s-26)

출처　[GitHub 03 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/03.%20System%20Design%20Framework/Readme.md)

<a id="s-04"></a>

### 1권 04장　처리율 제한 장치의 설계

**초당 100건 제한에서 1초 사이에 119건이 통과하면 오류인가?**

**설계**　고정 구간, 이동 구간, 평균 유입률 중 무엇을 보장할지 먼저 정한다. 최근 1초를 엄격히 제한하려면 승인 시각을 저장하고, 일시 폭주를 허용하려면 토큰 버킷을 검토한다. 누출 버킷은 대기열에서 일정 속도로 내보낼 때 유용하다.

**검증**　여러 서버가 같은 한도를 쓰면 판정과 갱신을 원자적으로 처리한다. 초 경계 전후의 최대 승인 건수, 429 비율과 TTL 없는 키를 함께 확인한다.

함께 보기　[‘초당 100건’의 다섯 가지 판정](#s-rate) · [키-값 저장소 설계](#s-06) · [분산 메시지 큐](#s-19)

출처　[GitHub 04 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/04.%20Rate%20Limiter/Readme.md)

<a id="s-05"></a>

### 1권 05장　안정 해시 설계

**노드를 하나 추가했을 때 어느 키를 옮겨야 하는가?**

**설계**　노드와 키를 같은 해시 링에 놓고 키 다음에 있는 노드로 배정한다. 새 노드가 맡는 구간만 이동한다. 노드마다 가상 노드를 여러 개 두면 부하 분포와 장비별 용량을 조절하기 쉽다.

**검증**　키 개수가 균등해도 인기 키 하나가 특정 노드에 몰릴 수 있다. 증설 전후의 이동 바이트, 노드별 요청량과 최대 지연을 따로 비교한다.

함께 보기　[키-값 저장소 설계](#s-06) · [URL 단축기 설계](#s-08) · [실시간 게임 순위표](#s-25)

출처　[GitHub 05 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/05.%20Consistent%20Hashing/Readme.md)

<a id="s-06"></a>

### 1권 06장　키-값 저장소 설계

**복제본이 다르게 응답하면 어느 값을 돌려줄 것인가?**

**설계**　고정된 복제본 3개에서 쓰기 2개, 읽기 2개를 요구하면 성공한 두 집합은 적어도 한 노드에서 만난다. 읽을 때 버전을 비교하고 낡은 복제본을 복구한다. 네트워크 분할 중 허용할 작업을 먼저 정의한다.

**검증**　이 교집합만으로 동시 쓰기의 순서나 선형 일관성이 보장되지는 않는다. 장애 복구 후 서로 다른 버전이 남는지, 병합이 필요한지 검증한다.

함께 보기　[안정 해시 설계](#s-05) · [구글 드라이브 설계](#s-15) · [분산 메시지 큐](#s-19)

출처　[GitHub 06 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/06.%20Key-Value%20Store/Readme.md)

<a id="s-07"></a>

### 1권 07장　분산 시스템을 위한 유일 ID 생성기 설계

**서로 통신하지 않는 서버에서 중복을 어떻게 막는가?**

**설계**　UUID, 중앙 발급기, 시간 기반 ID를 길이·정렬·중앙 의존성으로 비교한다. Snowflake 방식에서 시각, 작업자 번호, 같은 밀리초의 일련번호를 분리한다. 일련번호 12비트라면 작업자당 밀리초에 4,096개다.

**검증**　시간 역행, 작업자 번호 재사용, 일련번호 소진을 각각 시험한다. 발급기 하나에서 증가하는 ID가 전체 시스템의 확정 순서까지 나타내지는 않는다.

함께 보기　[URL 단축기 설계](#s-08) · [채팅 시스템 설계](#s-12) · [증권 거래소](#s-28)

출처　[GitHub 07 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/07.%20Unique-Id%20Generator/Readme.md)

<a id="s-08"></a>

### 1권 08장　URL 단축기 설계

**짧은 주소로 이동하는 속도와 클릭 집계를 어떻게 조율할까?**

**설계**　숫자 ID를 Base62로 표현하거나 후보 코드를 만들고 저장 시 유일성을 검사한다. 조회는 코드로 원래 URL을 찾고 인기 주소를 캐시한다. 변경·폐기 및 클릭 관측 요건에 맞춰 리다이렉트 상태와 캐시 정책을 정한다.

**검증**　영구 리다이렉트가 클라이언트에 저장되면 다음 클릭이 서버를 거치지 않을 수 있다. 코드 충돌과 만료 직전의 캐시 히트, 삭제 직후의 재접속을 검증한다.

함께 보기　[처리율 제한 장치의 설계](#s-04) · [분산 시스템을 위한 유일 ID 생성기 설계](#s-07) · [광고 클릭 이벤트 집계](#s-21)

출처　[GitHub 08 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/08.%20URL%20Shortener/Readme.md)

<a id="s-09"></a>

### 1권 09장　웹 크롤러 설계

**느린 사이트 하나가 전체 수집을 막지 않게 하려면?**

**설계**　수집 후보를 우선순위로 분류하고 호스트별 큐로 나눈다. 호스트마다 다음 요청 가능 시간을 관리한다. URL 정규화와 본문 중복 검사는 서로 다른 단계에서 수행한다.

**검증**　robots.txt와 사이트별 속도 제한을 지킨다. 재시도 상한을 두고 순환 링크, 중복 문서, 과도하게 큰 응답이 특정 큐의 대기 시간을 늘리는지 본다.

함께 보기　[처리율 제한 장치의 설계](#s-04) · [유튜브 설계](#s-14) · [분산 메시지 큐](#s-19)

출처　[GitHub 09 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/09.%20Web%20Crawler/Readme.md)

<a id="s-10"></a>

### 1권 10장　알림 시스템 설계

**큐에 남은 작업이 0인데 사용자가 알림을 못 받았다면?**

**설계**　요청 등록, 이벤트 발행, 소비, 제공사 접수, 최종 전달 결과를 별도 상태로 기록한다. 채널별 큐와 재시도 정책을 구분하고 발송 전에 수신 동의와 발송 가능 시간을 다시 확인한다.

**검증**　등록·발행은 트랜잭셔널 아웃박스로 연결할 수 있다. 제공사 접수 후 응답만 유실되면 발송 키로 조회하거나 대사한다. 대상 수에서 중복·정책 제외·전달·실패·미확정을 대조한다.

함께 보기　[분산 메시지 큐](#s-19) · [지표 모니터링 및 경보 시스템](#s-20) · [결제 시스템](#s-26)

출처　[GitHub 10 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/10.%20Notification%20System/Readme.md)

<a id="s-11"></a>

### 1권 11장　뉴스 피드 시스템 설계

**팔로워가 수백만인 계정의 새 글을 어디서 합칠까?**

**설계**　보통 계정은 발행할 때 팔로워별 피드에 글 ID를 써 두면 읽기가 빠르다. 팔로워가 많은 계정은 조회 시 별도로 가져와 합치면 발행 순간의 대량 쓰기를 줄일 수 있다.

**검증**　전환 기준은 팔로워 수와 실제 활성 비율, 쓰기 비용, 읽기 p99로 정한다. 게시물 삭제나 차단이 이미 생성된 피드에 얼마나 늦게 반영되는지 확인한다.

함께 보기　[채팅 시스템 설계](#s-12) · [검색어 자동완성 시스템](#s-13) · [분산 메시지 큐](#s-19)

출처　[GitHub 11 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/11.%20News%20Feed%20System/Readme.md)

<a id="s-12"></a>

### 1권 12장　채팅 시스템 설계

**기기 두 대가 재접속하면 어느 메시지부터 받아야 하는가?**

**설계**　WebSocket 연결을 담당하는 서버와 메시지를 영속화하는 경로를 분리한다. 대화별 순번, 클라이언트의 재시도 키, 기기별 수신 커서를 따로 둔다. 접속 상태는 하트비트와 만료 시간으로 추정한다.

**검증**　서버 저장, 상대 기기 수신, 읽음은 각각 의미가 다르다. 저장 직후 연결을 끊고 재전송해 중복 표시와 누락을 확인한다. 번호가 건너뛰면 누락 여부를 조회한다.

함께 보기　[분산 시스템을 위한 유일 ID 생성기 설계](#s-07) · [알림 시스템 설계](#s-10) · [주변 친구](#s-17)

출처　[GitHub 12 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/12.%20Chat%20System/Readme.md)

<a id="s-13"></a>

### 1권 13장　검색어 자동완성 시스템

**접두어를 입력할 때마다 전체 인기 순위를 다시 계산해야 할까?**

**설계**　검색어 빈도를 별도 경로에서 집계하고 트라이의 접두어마다 상위 K개 후보를 미리 저장한다. 조회는 해당 노드의 후보만 반환한다. 언어별 정규화와 갱신 주기를 정의한다.

**검증**　짧은 접두어에 트래픽이 몰리면 캐싱 효과가 크다. 스냅샷 갱신이 느리면 급상승어가 늦게 나타난다. 차단어 반영 시간과 인기 순위의 신선도를 따로 잰다.

함께 보기　[뉴스 피드 시스템 설계](#s-11) · [지표 모니터링 및 경보 시스템](#s-20) · [실시간 게임 순위표](#s-25)

출처　[GitHub 13 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/13.%20Search%20Autocomplete/Readme.md)

<a id="s-14"></a>

### 1권 14장　유튜브 설계

**동영상을 얼마나 잘게 나눠야 빨리 재생할 수 있는가?**

**설계**　API는 업로드 권한과 메타데이터를 관리하고 큰 파일은 객체 저장소로 보낸다. 인코딩과 미리보기 등은 선행 작업이 있는 DAG로 관리한다. 재생 시 플레이어가 네트워크와 버퍼에 맞춰 화질을 고른다.

**검증**　재전송용 바이트 조각, 인코딩 작업 단위, 재생 세그먼트는 별도로 정한다. 첫 재생 시간, 버퍼링 비율, 총 CPU 시간, CDN과 원본 전송 비용을 함께 비교한다.

함께 보기　[유튜브의 작업 분할과 전송 비용](#s-video) · [웹 크롤러 설계](#s-09) · [구글 드라이브 설계](#s-15) · [S3와 유사한 객체 저장소](#s-24)

출처　[GitHub 14 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/14.%20Youtube/Readme.md)

<a id="s-15"></a>

### 1권 15장　구글 드라이브 설계

**파일 앞에 한 줄을 삽입하면 어디까지 다시 보내야 할까?**

**설계**　블록과 버전별 블록 목록을 분리한다. 새 블록의 저장이 완료된 뒤 기준 버전이 여전히 최신일 때만 목록을 교체한다. 다른 기기는 변경 신호를 받아 마지막 동기화 지점부터 차이를 조회한다.

**검증**　같은 버전에서 시작한 동시 수정, 캐시의 이전 버전 재등록, 삭제 후 복구를 시험한다. 블록 수거 전에는 다른 버전의 참조와 보존 기간을 확인한다.

함께 보기　[구글 드라이브의 변경 블록과 버전 관리](#s-drive) · [키-값 저장소 설계](#s-06) · [S3와 유사한 객체 저장소](#s-24)

출처　[GitHub 15 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/15.%20Google%20Drive/Readme.md)

<a id="s-end"></a>

### 1권 16장　배움은 계속된다

**면접에서 제시한 가정을 어떻게 검증할 것인가?**

**복습 방법**　한국어판 1권의 마지막 장에 맞춘 별도 복습 과제다. 2장의 왕복 지연, 4장의 허용량, 15장의 변경량 중 하나를 고른다. 가정과 예상값을 먼저 적은 뒤 한 변수만 바꿔 비교한다.

**검증**　결과를 환경·입력·관측값·예외·선택 순으로 기록한다. 예컨대 고정 분할이 유리한 끝 추가와 내용 기반 분할이 유리한 중간 삽입을 한 표에 나란히 놓는다. 이 항목은 영문 저장소에 별도 파일이 없다.

함께 보기　[개략적인 규모 추정](#s-02) · [처리율 제한 장치의 설계](#s-04) · [구글 드라이브 설계](#s-15)

출처　[1권 목차](https://www.yes24.com/product/goods/103413340)

## 2권 · 응용 설계 본문

<a id="s-16"></a>

### 2권 01장　근접성 서비스

**검색 반경 안의 가게를 경계에서 빠뜨리지 않으려면?**

**설계**　Geohash, 격자, 쿼드트리 등으로 검색 원과 겹치는 셀을 먼저 고른다. 인접 셀의 후보까지 합친 다음 실제 거리를 계산해 반경 밖의 가게를 제외한다. 위치 색인과 가게 상세 정보는 갱신 빈도가 다르다.

**검증**　도심과 외곽에서 후보 수를 비교한다. 셀 경계 양쪽에 가게를 놓고 전수 거리 계산과 대조해 누락과 중복을 확인한다.

함께 보기　[주변 친구](#s-17) · [구글 맵](#s-18)

출처　[GitHub 16 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/16.%20Proximity%20Service/Readme.md)

<a id="s-17"></a>

### 2권 02장　주변 친구

**가게 검색과 친구 위치 공유의 부하는 왜 다른가?**

**설계**　움직이는 사용자는 위치를 자주 갱신한다. 최신 좌표와 시각을 TTL이 있는 캐시에 두고, 접속 중인 친구에게는 발행·구독과 WebSocket으로 변경을 알린다. 재접속 시에는 현재 상태를 다시 읽는다.

**검증**　친구 수와 갱신 빈도의 곱만큼 전달량이 커진다. 위치 공유를 끈 뒤 과거 이벤트가 늦게 도착해도 표시되지 않도록 권한과 버전을 확인한다.

함께 보기　[채팅 시스템 설계](#s-12) · [근접성 서비스](#s-16) · [분산 메시지 큐](#s-19)

출처　[GitHub 17 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/17.%20Nearby%20Friends/README.md)

<a id="s-18"></a>

### 2권 03장　구글 맵

**지도를 보여주는 일과 경로를 찾는 일을 왜 분리하는가?**

**설계**　지도는 확대 단계별 타일로 만들어 CDN에서 배포한다. 경로 탐색은 도로 그래프의 연결과 이동 비용을 사용한다. 위치 갱신과 교통 변화는 예상 도착 시각을 갱신하는 경로로 보낸다.

**검증**　정적 타일 적중률과 경로 계산 지연, 도착 시각 오차는 별개다. 한 구간을 폐쇄했을 때 우회 경로가 언제 반영되는지와 구역 경계 연결을 시험한다.

함께 보기　[유튜브 설계](#s-14) · [근접성 서비스](#s-16) · [주변 친구](#s-17)

출처　[GitHub 18 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/18.%20Google%20Maps/README.md)

<a id="s-19"></a>

### 2권 04장　분산 메시지 큐

**처리가 끝난 직후 소비자가 죽으면 어떤 일이 생기는가?**

**설계**　파티션별 로그와 오프셋으로 순서를 관리한다. 소비자 그룹이 파티션을 분담한다. 복제본 확인 범위는 생산자의 성공 응답 조건을, 오프셋 확정 시점은 소비자의 재처리 범위를 정한다.

**검증**　DB 반영 직후 오프셋 확정 전에 중단하면 같은 메시지가 다시 들어올 수 있다. 이벤트 ID로 중복 반영을 막고 재할당 시 순서가 필요한 키가 같은 파티션에 있는지 본다.

함께 보기　[알림 시스템 설계](#s-10) · [지표 모니터링 및 경보 시스템](#s-20) · [광고 클릭 이벤트 집계](#s-21)

출처　[GitHub 19 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/19.%20Distributed%20Message%20Queue/README.md)

<a id="s-20"></a>

### 2권 05장　지표 모니터링 및 경보 시스템

**지표를 더 세분화하면 언제 운영 비용이 급증할까?**

**설계**　수집, 전송, 시계열 저장, 질의와 경보를 분리한다. 지표명과 라벨 조합마다 시계열이 생기므로 사용자 ID처럼 종류가 많은 값은 로그나 트레이스에서 조회한다. 오래된 자료는 용도에 맞게 집계한다.

**검증**　실제 요청이 0인 경우와 수집 중단을 분리한다. 외부 점검과 마지막 수집 시각을 함께 보고 경보 중복 억제, 지속 시간, 복구 통지를 시험한다.

함께 보기　[사용자 수에 따른 규모 확장성](#s-01) · [개략적인 규모 추정](#s-02) · [알림 시스템 설계](#s-10)

출처　[GitHub 20 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/20.%20Metrics%20Monitoring%20and%20Alerting%20System/README.md)

<a id="s-21"></a>

### 2권 06장　광고 클릭 이벤트 집계

**자정이 지나 도착한 전날 클릭을 어느 날에 넣을까?**

**설계**　이벤트 발생 시각으로 집계 창을 정하고 워터마크로 지연 허용 범위를 둔다. 클릭 ID로 재전송을 식별한다. 빠른 잠정 집계와 원본 로그를 다시 읽어 만드는 정산용 결과를 구분한다.

**검증**　누락·중복·늦은 도착을 섞어 재생한다. 재집계가 이미 반영한 금액에 다시 더해지지 않도록 집계 버전이나 차액을 관리하고 일별 총계와 세부 합을 대조한다.

함께 보기　[URL 단축기 설계](#s-08) · [분산 메시지 큐](#s-19) · [결제 시스템](#s-26)

출처　[GitHub 21 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/21.%20Ad%20Click%20Event%20Aggregation/README.md)

<a id="s-22"></a>

### 2권 07장　호텔 예약 시스템

**여러 날짜에 걸친 마지막 객실을 두 사람이 동시에 예약하면?**

**설계**　호텔·객실 유형·숙박일별 재고를 관리한다. 체크인부터 체크아웃 전날까지 모든 날짜에 재고가 남아 있어야 한다. 같은 트랜잭션에서 날짜 순으로 조건부 갱신하고 한 날짜라도 실패하면 전체를 되돌린다.

**검증**　같은 예약의 재시도는 멱등 키로, 서로 다른 사람의 경쟁은 재고 조건이나 잠금으로 처리한다. 동시 요청과 결제 지연을 섞어 음수 재고, 부분 점유와 만료 후 승인을 확인한다.

함께 보기　[처리율 제한 장치의 설계](#s-04) · [분산 메시지 큐](#s-19) · [결제 시스템](#s-26)

출처　[GitHub 22 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/22.%20Hotel%20Reservation%20System/README.md)

<a id="s-23"></a>

### 2권 08장　분산 이메일 서비스

**대용량 첨부 파일 때문에 받은편지함 조회까지 느려질 이유가 있을까?**

**설계**　메일 전송에는 SMTP 경로를 사용하고 조회용 메타데이터, 본문·첨부 객체, 검색 색인을 나눈다. 사용자별 목록은 시간순으로 조회하며 외부 메일 서버의 일시 실패는 별도 큐에서 재시도한다.

**검증**　발송 요청 수락과 상대 서버 전달을 구분한다. 중복 전송, 영구 반송, 수신 직후 검색 지연, 첨부 파일만 남는 경우를 추적한다.

함께 보기　[알림 시스템 설계](#s-10) · [분산 메시지 큐](#s-19) · [S3와 유사한 객체 저장소](#s-24)

출처　[GitHub 23 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/23.%20Distributed%20Email%20Service/README.md)

<a id="s-24"></a>

### 2권 09장　S3와 유사한 객체 저장소

**업로드 중단과 객체 삭제 사이에서 남는 조각을 어떻게 처리할까?**

**설계**　버킷·키·버전과 실제 데이터 위치를 분리한다. 큰 파일은 여러 부분으로 나눠 올리고 필요한 부분의 체크섬이 모두 맞으면 완성된 버전을 공개한다. 복제와 삭제 코딩의 저장 비용과 복구 비용을 비교한다.

**검증**　완료 요청을 재시도해도 같은 결과를 얻도록 업로드 ID를 사용한다. 미완료 조각과 참조 중인 버전을 구분해 회수한다. 손상된 조각 복구 시간도 잰다.

함께 보기　[유튜브 설계](#s-14) · [구글 드라이브 설계](#s-15) · [분산 이메일 서비스](#s-23)

출처　[GitHub 24 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/24.%20S3-like%20Object%20Storage/README.md)

<a id="s-25"></a>

### 2권 10장　실시간 게임 순위표

**전체 상위 10명과 내 주변 10명을 동시에 빠르게 구하려면?**

**설계**　Redis 정렬 집합에 사용자별 점수를 두면 순위와 구간을 조회할 수 있다. 동점 규칙과 시즌 경계를 먼저 정한다. 데이터가 여러 샤드에 걸치면 상위 K개 병합과 개인의 전역 순위 계산은 비용이 다르다.

**검증**　점수 증가 이벤트를 중복 반영하지 않게 한다. 동일 점수, 시즌 교체 직전의 지연 이벤트, 순위표 재구축 후 결과를 원본 점수와 대조한다.

함께 보기　[안정 해시 설계](#s-05) · [검색어 자동완성 시스템](#s-13) · [분산 메시지 큐](#s-19)

출처　[GitHub 25 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/25.%20Real-time%20Gaming%20Leaderboard/README.md)

<a id="s-26"></a>

### 2권 11장　결제 시스템

**결제 요청이 타임아웃되면 다시 승인해도 되는가?**

**설계**　주문과 결제 시도를 분리하고 외부 결제사와 주고받는 요청에 고정된 멱등 키를 부여한다. 응답을 받지 못하면 결과 미확정 상태로 기록한다. 조회·웹훅·대사로 실제 승인 여부를 확정하고 원장에 반영한다.

**검증**　결제사 승인 후 내부 저장 전 중단, 중복 웹훅, 취소 후 늦게 도착한 승인을 시험한다. 같은 거래의 중복 청구 여부와 통화별 차변·대변 합계를 대조한다.

함께 보기　[알림 시스템 설계](#s-10) · [호텔 예약 시스템](#s-22) · [전자 지갑](#s-27)

출처　[GitHub 26 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/26.%20Payment%20System/README.md)

<a id="s-27"></a>

### 2권 12장　전자 지갑

**서로 다른 샤드에 있는 두 계좌를 어떻게 이체하는가?**

**설계**　한 DB에서는 출금과 입금을 단일 트랜잭션으로 묶는다. 샤드가 갈리면 금액을 먼저 예약하고 확정 또는 해제하는 TCC, 보상 작업을 갖춘 사가, 순서가 있는 원장 이벤트를 비교한다.

**검증**　이체 ID마다 허용할 상태 전이를 정한다. 재시도·역순 도착·재시작 후에도 수수료와 보류액을 포함한 자금 총계가 보존되고 원장 재생 결과가 잔액과 일치해야 한다.

함께 보기　[키-값 저장소 설계](#s-06) · [분산 메시지 큐](#s-19) · [결제 시스템](#s-26)

출처　[GitHub 27 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/27.%20%20Digital%20Wallet/README.md)

<a id="s-28"></a>

### 2권 13장　증권 거래소

**장애 후 주문을 다시 처리했을 때 같은 체결 결과를 만들려면?**

**설계**　주문 접수 순서를 시퀀서로 확정하고 호가창에서 가격 우선, 동가에서는 시간 우선 같은 규칙을 결정적으로 적용한다. 시세 배포와 보고서 처리는 주문 매칭 경로에서 분리한다.

**검증**　같은 스냅샷과 이후 입력 로그를 두 번 재생해 주문 잔량, 체결 순서, 호가창을 대조한다. 중앙값과 p99.99 지연을 분리해 일부 주문만 오래 기다리는지 확인한다.

함께 보기　[분산 시스템을 위한 유일 ID 생성기 설계](#s-07) · [분산 메시지 큐](#s-19) · [전자 지갑](#s-27)

출처　[GitHub 28 원문](https://github.com/hyungkishin/system-design-notes/blob/9d8388721e7231442763ad37398b8d82224aa68f/28.%20Stock%20Exchange/README.md)

## 심화 · 실험과 운영 본문

<a id="s-lb"></a>

### 운영 01　로드 밸런서도 단일 장애점이 될 수 있다

**LB가 한 대뿐이면 뒤에 앱 서버가 몇 대든 진입 경로가 끊긴다. 이중화 방법마다 장애를 감지하고 경로를 전환하는 주체가 다르다.**

| 장애 범위 | 방식 | 전환 원리 | 남는 위험 |
| --- | --- | --- | --- |
| 같은 네트워크 | VRRP와 VIP | 대기 장비가 가상 IP를 인수 | 기존 연결 단절, 이중 활성 |
| 다중 경로 | ECMP와 Anycast | 정상 경로로 라우팅을 수렴 | 경로 변경 중 연결 재설정 |
| 리전 간 | DNS 분산 | 정상 엔드포인트를 응답 | 리졸버 캐시와 기존 연결 |
| 클라우드 | 다중 AZ 관리형 LB | 여러 영역에 진입점 배치 | 공통 설정 오류와 잔여 용량 부족 |

**용량 예시**　동일한 세 영역이 부하를 균등 분담하다 한 곳을 잃으면 남은 영역의 부하는 각각 1.5배다. 정상 시 60%라면 이론상 90%다. 실제로는 재시도와 쏠림에 쓸 여유가 더 필요하다.

**운영 점검**　공용 DB 지연으로 모든 대상이 동시에 제외되는지, 전체 대상 비정상 시 LB가 어떻게 처리하는지 확인한다. 인증서 만료와 잘못된 설정은 이중화된 장비에 동시에 영향을 줄 수 있다.

**배포 순서**　새 요청 유입을 멈추고 진행 중인 연결의 종료를 기다린 뒤 프로세스를 내린다. 외부에서 트래픽을 유지하면서 오류 건수와 복구 시간을 측정한다. 재시도는 멱등성이 있는 요청에 한해 총량을 제한한다.

함께 보기　[사용자 수에 따른 규모 확장성](#s-01) · [지표 모니터링 및 경보 시스템](#s-20)

출처　[로드 밸런서는 SPOF가 아닌가? — 로드 밸런서 가용성](https://velog.io/@choco3193/%EB%A1%9C%EB%93%9C-%EB%B0%B8%EB%9F%B0%EC%84%9C%EB%8A%94-SPOF%EA%B0%80-%EC%95%84%EB%8B%8C%EA%B0%80-%EB%A1%9C%EB%93%9C-%EB%B0%B8%EB%9F%B0%EC%84%9C-%EA%B0%80%EC%9A%A9%EC%84%B1)

<a id="s-p1"></a>

### 실험 02　메모리 접근 패턴과 포인터 추적

**다음 주소가 직전 읽기 결과에 의존하는 체인을 만든다. 합산 루프의 병렬 읽기와 순차 접근의 미리 읽기 효과를 따로 관찰할 수 있다.**

| 측정 항목 | 원문 결과 | 해석 |
| --- | --- | --- |
| 작은 작업 집합의 무작위 접근 | 1.14 ns | 캐시에 들어가는 경우 |
| 큰 작업 집합의 무작위 접근 | 113.84 ns | 다음 주소 예측이 어려운 경우 |
| 128 B 고정 간격 | 8.79 ns | 규칙적인 주소라 미리 읽기가 가능 |

**실험 조건**　Apple M5 Pro, macOS 26.3, C 컴파일 옵션 -O2. 원문에서 관측한 캐시 라인은 128 B다. 기종이 바뀌면 경계와 지연도 다시 확인한다.

**검증**　작업 집합 크기만 바꾼 실험과 접근 간격만 바꾼 실험을 나눈다. 측정 결과가 최적화로 사라지지 않도록 최종 인덱스를 사용한다.

함께 보기　[개략적인 규모 추정](#s-02) · [경합과 캐시 라인 공유](#s-p2)

출처　[P1 · 포인터 체이싱](https://claude.ai/artifact/Ty5w6rZBvMQvq9HshHrioj)

<a id="s-p2"></a>

### 실험 03　경합과 캐시 라인 공유

**스레드별 변수라도 같은 캐시 라인에 있으면 쓰기 때마다 코어 사이에 소유권 이전이 발생할 수 있다. 이를 거짓 공유(false sharing)라고 한다.**

| 비교 | 원문 관측 | 판단 |
| --- | --- | --- |
| 무경합 뮤텍스 | 약 7.72 ns | 이 값만으로 경합 비용을 예측할 수 없음 |
| 카운터 간격 8 B와 128 B 비교 | C 18.8배, JVM 5.9배 차이 | 배치에 따라 처리량이 달라짐 |

**실험 조건**　Apple M5 Pro 15코어, 캐시 라인 128 B, JDK 21. 총 연산 수를 고정하고 스레드 수와 카운터 간격을 바꾼다.

**설계 판단**　관측용 카운터에는 LongAdder처럼 경합을 분산하는 방법이 유용하다. 동시 갱신 중 sum()은 원자적 스냅샷을 보장하지 않으므로 마지막 재고 한 개의 판매 허용 여부에는 쓰지 않는다.

함께 보기　[개략적인 규모 추정](#s-02) · [메모리 접근 패턴과 포인터 추적](#s-p1) · [실시간 게임 순위표](#s-25)

출처　[P2 · 캐시 라인 핑퐁](https://claude.ai/artifact/4eRSgG8qiGMuETFRabEa6P)

<a id="s-p3"></a>

### 실험 04　쓰기 완료와 디스크 내구성

**애플리케이션이 쓰기 성공을 받은 시점과 전원 장애에도 데이터가 남을 시점은 다를 수 있다. 어느 시점에 응답하는지에 따라 비용이 달라진다.**

| 4 KB 쓰기 정책 | 원문 p99 | 관찰할 비용 |
| --- | --- | --- |
| write | 0.011 ms | 운영체제에 쓰기 전달 |
| fsync | 1.166 ms | 파일 동기화 대기 |
| F_FULLFSYNC | 6.384 ms | macOS에서 추가 장치 플러시 요청 |

**실험 조건**　Apple M5 Pro, APFS, 내장 NVMe, 테스트 파일 256 MB. 원문의 랜덤 4 KB 읽기와 순차 1 MB 읽기는 요청 크기도 다르다. 접근 순서의 효과만 비교하려면 블록 크기와 대기열 깊이를 맞춘다.

**해석**　한 번에 한 건씩 평균 3.3 ms를 기다린다는 가정이면 초당 약 303회다. 한 번의 동기화로 여러 건을 확정하는 그룹 커밋을 쓰면 트랜잭션 처리량은 달라진다. 이 값은 전체 DB의 처리 한도가 아니다.

함께 보기　[개략적인 규모 추정](#s-02) · [분산 메시지 큐](#s-19) · [전자 지갑](#s-27)

출처　[P3 · 내구성의 층계](https://claude.ai/artifact/LFFUJ2rLpchaPGsE3C9WBy)

<a id="s-p4"></a>

### 실험 05　네트워크 왕복과 일괄 조회

**서버가 메모리에서 처리해도 호출마다 응답을 기다리면 지연이 누적된다. 결과가 서로 독립적일 때 묶어서 요청할 수 있다.**

| 1,000건 조회 방식 | 원문 상대 속도 | 줄어드는 작업 |
| --- | --- | --- |
| 순차 요청 | 기준 1배 | 요청마다 응답 대기 |
| 파이프라이닝 | 약 5.9배 | 요청 사이의 대기 |
| MGET 방식의 일괄 조회 | 약 184배 | 대기와 개별 명령 처리 |

**실험 조건**　Python 표준 라이브러리로 만든 루프백 KV 서버다. Redis 제품 벤치마크로 인용할 수 없다. 예컨대 RTT가 0.5 ms라면 직렬 왕복 1,000회의 대기만 약 500 ms다.

**적용**　요청 수, 총 바이트, CPU 시간, 연결 풀 대기, p99를 함께 기록한다. 대형 일괄 조회는 응답 버퍼와 다른 요청의 지연을 늘릴 수 있으므로 묶음 크기별로 비교한다.

함께 보기　[개략적인 규모 추정](#s-02) · [키-값 저장소 설계](#s-06) · [뉴스 피드 시스템 설계](#s-11)

출처　[P4 · 왕복 횟수의 지배](https://claude.ai/artifact/J2sdoLaUUJULfbc253r57V)

<a id="s-rate"></a>

### 실험 06　‘초당 100건’의 다섯 가지 판정

**초 경계 전후 약 0.2초에 요청을 몰아넣고 연속된 1초에 최대 몇 건이 통과했는지 관찰한 실험이다. 이동 구간 상한과 충전률은 서로 다른 조건이다.**

| 알고리즘 | 최대 승인 수 | 해석 |
| --- | --- | --- |
| 고정 윈도우 | 200건 | 경계 양쪽에서 각각 100건 승인 |
| 슬라이딩 로그 | 100건 | 최근 1초의 승인 시각을 직접 저장 |
| 슬라이딩 카운터 | 110건 | 이전 구간의 비중을 근사 |
| 토큰 버킷 | 119건 | 초기 토큰 100개와 0.19초 동안 충전한 19개 |
| GCRA | 119건 | 동일한 버스트 허용량을 시각으로 표현 |

**자료 구분**　GitHub 4장의 다섯 항목에는 누출 버킷이 들어 있다. 공유 실험에서는 그 자리에 GCRA를 넣었다. 두 목록을 합치면 서로 다른 방식이 여섯 개다.

**장애 재현 조건**　첫 증가 때만 만료를 설정하는 구현에서 Redis INCR 다음 EXPIRE 전에 프로세스가 중단되면 만료 없는 키가 남는다. 고정 키를 계속 재사용하면 차단이 길어질 수 있다. 키 수명과 갱신을 Lua 스크립트 한 번에 처리하고 TTL 누락을 점검한다.

**검증**　Java 21 실험과 Redis 6.2 재현에서 보고한 값이다. 승인 기록의 시간 정밀도, 같은 시각 요청의 구분, 거절 건의 기록 여부를 함께 명시해야 비교할 수 있다.

함께 보기　[처리율 제한 장치의 설계](#s-04) · [키-값 저장소 설계](#s-06)

출처　[CH4 · 한도의 계약](https://claude.ai/artifact/S7a8YxTnxKkbaozhd1bKak)

<a id="s-video"></a>

### 실험 07　유튜브의 작업 분할과 전송 비용

**10분 영상 한 편, 화질 5종, 워커 50개, 작업당 부가 비용 0.8초를 가정한 Java 21 가상 시계 시뮬레이션이다. 재생에 쓰는 세그먼트와 인코딩에 배정하는 작업 단위를 따로 본다.**

| 분할 길이 | 작업 수 | CPU 시간 합계 | 전체 완료 시간 |
| --- | --- | --- | --- |
| 통째로 | 10 | 1,214초 | 622초 |
| 60초 | 55 | 1,416초 | 124초 |
| 10초 | 305 | 1,515초 | 49.7초 |
| 4초 | 755 | 1,931초 | 63.1초 |
| 2초 | 1,505 | 2,571초 | 71.0초 |

**분할과 큐**　표의 조건에서 10초가 가장 빠르다. 더 잘게 자르면 작업 준비 시간이 늘어난다. 별도 큐 실험에서 짧은 작업 우선 정책은 짧은 영상의 p99를 46.4초에서 11.5초로 줄였지만 긴 영상의 p99는 123초에서 542초로 늘었다.

**업로드와 재생**　MB당 독립적인 중단 확률을 1%로 놓으면 300 MB를 한 번에 보낼 성공 확률은 0.99의 300제곱, 약 4.9%다. 재개 업로드는 재전송량을 줄인다. ABR은 재생 중 처리량과 버퍼를 보고 다음 세그먼트의 화질을 조절한다.

**비용**　500만 명이 매일 5편씩 평균 0.3 GB를 모두 보고 GB당 0.02달러를 지불한다고 가정하면 하루 15만 달러다. 원문의 Zipf 모형에서는 상위 1% 영상이 조회의 51.6%를 차지한다. 실제 캐시 배치는 지역별 조회와 원본 전송료까지 비교해야 한다.

함께 보기　[유튜브 설계](#s-14) · [웹 크롤러 설계](#s-09) · [S3와 유사한 객체 저장소](#s-24)

출처　[CH14 · 조각과 꼬리](https://claude.ai/artifact/F8TuUa2imHLrURerVvv4Ao)

<a id="s-drive"></a>

### 실험 08　구글 드라이브의 변경 블록과 버전 관리

**원문에서 64 MB로 표기한 파일을 편집한 뒤 다시 보내야 할 양을 비교했다. 고정 크기 분할은 정해진 위치에서, 내용 기반 분할(CDC)은 데이터 패턴에 따라 경계를 정한다.**

| 편집 유형 | 고정 4 MB | CDC 평균 4 MB | CDC 평균 1 MB |
| --- | --- | --- | --- |
| 끝에 1 MB 추가 | 1.0 MB | 4.6 MB | 3.7 MB |
| 30 MB 부근에 1 MB 덮어쓰기 | 4.2 MB | 9.7 MB | 5.2 MB |
| 100 KB 지점에 1 KB 삽입 | 67.1 MB | 9.0 MB | 2.3 MB |
| 100 KB 지점에서 1 KB 삭제 | 67.1 MB | 9.0 MB | 2.3 MB |

**수치 대조**　삽입 행에서 고정 4 MB는 CDC 평균 4 MB보다 약 7.5배, 평균 1 MB보다 약 29.2배 많이 보낸다. 원문 제목의 64배는 표로 재현되지 않는다. 파일 크기와 전송량은 원문 단위를 유지했다.

**동기화**　추가가 잦은 로그와 중간 삽입이 잦은 문서는 결과가 다르다. 분할을 작게 하면 블록 목록과 조회 수가 커진다. 압축은 파일 종류별로 이득을 재고 버전별로 변경된 블록만 새로 저장한다.

**일관성**　캐시 삭제 직후 늦은 읽기가 이전 값을 다시 넣는 경합은 버전 검사나 리스로 막는다. 권한을 회수한 뒤 새 내용을 공개할 때는 권한 조회가 필요한 시점 이상을 반영했는지도 확인한다. 충돌과 권한 모델의 모의 실험을 실제 서비스 성과와 구분한다.

함께 보기　[구글 드라이브 설계](#s-15) · [키-값 저장소 설계](#s-06) · [S3와 유사한 객체 저장소](#s-24)

출처　[CH15 · 바뀐 블록만](https://claude.ai/artifact/1WjdgDWErvCwKniTEK3SwC)

## 문서 추출 · OCR 본문

<a id="s-ocr"></a>

### OCR 01　PDF 추출과 OCR 도구 선택

**문서에 글자 정보가 남아 있는지부터 확인한다. 한 파일 안에서도 본문과 스캔 부록의 처리 방식이 달라질 수 있다. 아래는 세 저장소를 바탕으로 정리한 도구 선택안이다.**

| 입력 | 첫 번째 후보 | 확인할 항목 |
| --- | --- | --- |
| 선택·복사가 되는 PDF | OpenDataLoader PDF 로컬 모드 | 읽기 순서, 표의 행·열, 좌표 |
| 활자 위주의 한영 스캔 | Tesseract 또는 OpenDataLoader 하이브리드 | 언어팩, 회전, 숫자와 기호 오인식 |
| 셀 병합·필기·복잡한 서식 | Chandra와 하이브리드 결과 대조 | 누락 셀, 잘못 생성된 값, 추론 시간 |

**처리 순서**　텍스트 수와 실제 렌더링을 표본 대조한다. 원문 텍스트가 깨진 페이지만 이미지 기반으로 재처리하고 페이지 번호와 좌표를 유지한다. 파일 전체에 OCR을 다시 적용하면 이미 정확한 텍스트가 변할 수 있다.

**자료 보관**　원본과 추출 결과를 분리한다. 문서 ID, 원본 버전, 페이지, 좌표, 엔진과 설정, 검수 상태를 함께 남기면 검색 결과에서 원문 위치로 돌아갈 수 있다.

**범위**　세 프로젝트는 서로 역할이 다르다. 아래 예시는 각 도구의 설치와 모델 준비를 전제로 한다. 동일한 한국어 문서에 세 도구를 실행해 얻은 순위는 없다.

함께 보기　[OpenDataLoader PDF](#s-odl) · [Tesseract OCR](#s-tess) · [Chandra OCR](#s-cha) · [같은 문서로 세 도구 비교하기](#s-eval)

출처　[Chandra](https://github.com/datalab-to/chandra) · [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf) · [Tesseract](https://github.com/tesseract-ocr/tesseract)

<a id="s-odl"></a>

### OCR 02　OpenDataLoader PDF

**텍스트가 있는 PDF에서 제목, 문단, 표와 위치를 추출해 읽기용 Markdown과 구조 검증용 JSON을 함께 만들 수 있다. 스캔·복잡한 표 등에는 하이브리드 모드를 비교한다.**

**실행 환경**　기본 엔진은 Java 11 이상이 필요하다. Python 예시는 3.11 이상을 기준으로 한다. 여러 파일은 한 번에 전달하면 매 호출마다 JVM을 띄우는 비용을 줄일 수 있다.

**혼합 문서**　하이브리드 백엔드에서 Tesseract를 지정할 수 있다. 태그가 있는 PDF에서 구조 트리 사용 옵션이 우선되면 하이브리드 처리가 생략될 수 있으므로 선택된 경로를 기록한다.

**검증**　두 단 문서에서 왼쪽과 오른쪽 문장이 섞이는지, 표 머리글과 데이터 셀이 대응하는지, JSON 좌표가 실제 페이지에 맞는지 확인한다.

```python
import opendataloader_pdf as odl
odl.convert(input_path=["input.pdf"], output_dir="out", format="markdown,json")
```

함께 보기　[PDF 추출과 OCR 도구 선택](#s-ocr) · [Tesseract OCR](#s-tess) · [같은 문서로 세 도구 비교하기](#s-eval)

출처　[OpenDataLoader PDF README](https://github.com/opendataloader-project/opendataloader-pdf/blob/3b64084804dd111275d4acc94f3f44b0daad983a/README.md)

<a id="s-tess"></a>

### OCR 03　Tesseract OCR

**이미지에서 글자를 읽는 엔진이다. PDF를 직접 입력하려면 먼저 각 페이지를 이미지로 렌더링해야 한다. 검색 가능한 PDF를 출력할 수 있다는 점과 구분한다.**

**한글 입력**　kor와 eng 언어 데이터를 설치하고 사용 가능한 언어 목록을 확인한다. CLI에서는 kor+eng를 쓴다. OpenDataLoader 하이브리드의 Tesseract 설정은 kor,eng 형식이다.

**검증**　원본, 기울기 보정, 여백 조정 결과를 같은 페이지로 비교한다. 글자 위치와 신뢰도가 필요한 경우 TSV나 hOCR을 보관한다. 단어를 맞게 읽어도 셀 간 관계는 별도 검증이 필요하다.

```sh
tesseract --list-langs
tesseract page.png page -l kor+eng tsv
```

함께 보기　[PDF 추출과 OCR 도구 선택](#s-ocr) · [OpenDataLoader PDF](#s-odl) · [같은 문서로 세 도구 비교하기](#s-eval)

출처　[Tesseract README](https://github.com/tesseract-ocr/tesseract/blob/f39a372d2cb4f4740a0f5204b8f000e8c13fcbb2/README.md) · [지원 입력 형식](https://tesseract-ocr.github.io/tessdoc/InputFormats.html) · [한글 언어 데이터](https://github.com/tesseract-ocr/tessdata/blob/main/kor.traineddata)

<a id="s-cha"></a>

### OCR 04　Chandra OCR

**이미지와 PDF에서 표·서식·필기를 포함한 레이아웃을 구조화된 HTML, Markdown, JSON 등으로 추출한다. 숫자나 빈칸을 원본과 대조할 수 있는 검수 절차가 필요하다.**

**실행 방식**　Hugging Face를 통한 로컬 실행과 vLLM 서버 추론을 구분한다. 장비, 페이지 크기, 동시 처리 수, 첫 실행 시 모델 준비 시간을 분리해 기록한다.

**사용 조건**　저장소 코드는 Apache 2.0이고 모델 가중치에는 별도의 Modified OpenRAIL-M 조건이 있다. 상용 도입 시 현재 사용하려는 모델 버전의 조건을 원문에서 확인한다.

**확인 항목**　병합 셀의 열 정렬, 손글씨 숫자와 단위, 빈칸이 임의의 값으로 채워졌는지를 검수한다. 표가 보기 좋게 변환되어도 값이 정확한지는 별개다.

```sh
chandra input.pdf ./out --method hf
```

함께 보기　[PDF 추출과 OCR 도구 선택](#s-ocr) · [OpenDataLoader PDF](#s-odl) · [같은 문서로 세 도구 비교하기](#s-eval)

출처　[Chandra README](https://github.com/datalab-to/chandra/blob/bc48c3de050e8d9926eeb0e6822f5c6c4ab7a9df/README.md) · [모델 사용 조건](https://github.com/datalab-to/chandra/blob/bc48c3de050e8d9926eeb0e6822f5c6c4ab7a9df/MODEL_LICENSE)

<a id="s-eval"></a>

### OCR 05　같은 문서로 세 도구 비교하기

**평가 예시다. 한글 본문, 한영 스캔, 다단 편집, 표·서식, 손글씨에서 각각 10페이지씩 고르면 50페이지다. 원본과 대조한 정답을 먼저 고정한다.**

| 항목 | 측정 방법 | 확인할 실패 |
| --- | --- | --- |
| 문자 오류율 CER | 문자 삽입·삭제·치환 수 합계를 정답 글자 수로 나눔 | 띄어쓰기와 한글 정규화 기준 차이 |
| 핵심 필드 | 정답과 일치한 필드 수를 전체 필드 수로 나눔 | 금액, 날짜, 식별자, 빈칸 오인식 |
| 표 복원 | 행·열 위치와 값이 모두 맞는 셀 수를 정답 셀 수로 나눔 | 행 밀림, 병합 셀 분리, 추가 셀은 별도 집계 |
| 처리 비용 | 첫 실행과 반복 실행의 초당 페이지 수 및 페이지당 p95 기록 | 모델 준비, 메모리 부족, 타임아웃 |

**공정한 비교**　같은 페이지·해상도와 동일한 정규화 규칙을 사용한다. 입력 변환 시간까지 포함한 전체 지연과 엔진 처리 시간을 별도로 적는다. 실패 페이지도 분모에 남긴다.

**선정**　중요 필드와 문서 구조의 최소 통과 기준을 먼저 정한다. 기준을 넘긴 경로끼리 처리 비용과 사람의 검수 시간을 비교하고, 실패 사례는 다음 버전의 회귀 테스트에 추가한다.

함께 보기　[PDF 추출과 OCR 도구 선택](#s-ocr) · [개략적인 규모 추정](#s-02) · [지표 모니터링 및 경보 시스템](#s-20)

출처　[Chandra](https://github.com/datalab-to/chandra) · [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf) · [Tesseract](https://github.com/tesseract-ocr/tesseract)

## 출처와 범위

영문 학습 노트의 기준 커밋은 9d83887이다. 한국어판 목차에서 해당하는 영문 노트와 실험 자료로 이동할 수 있다.

영문 자료는 책을 읽고 작성한 공개 학습 노트다. 1권 16장 복습은 자료집에서 보충했다. Claude와 Velog는 한국어 요약과 원문 링크, 문서 추출 도구는 비교 및 실행 예시와 공식 저장소를 제공한다.

영문 노트의 장 번호는 두 권을 이어서 매겼다. 한국어판 2권의 전자 지갑은 저장소 27장, 증권 거래소는 28장에 해당한다.

확인한 커밋　[9d8388721e7231442763ad37398b8d82224aa68f](https://github.com/hyungkishin/system-design-notes/commit/9d8388721e7231442763ad37398b8d82224aa68f)

- [GitHub · hyungkishin 저장소 목록](https://github.com/hyungkishin?tab=repositories)
- [hyungkishin/system-design-notes](https://github.com/hyungkishin/system-design-notes)
- [liquidslr/system-design-notes](https://github.com/liquidslr/system-design-notes)
- [1권 목차 · 예스24](https://www.yes24.com/product/goods/103413340)
- [2권 목차 · 출판유통통합전산망](https://bnk.kpipa.or.kr/home/v3/addition/adiPromoMetaDataView02/seq_20231213163044434867)
- [CH14 · 조각과 꼬리](https://claude.ai/artifact/F8TuUa2imHLrURerVvv4Ao)
- [CH15 · 바뀐 블록만](https://claude.ai/artifact/1WjdgDWErvCwKniTEK3SwC)
- [CH4 · 한도의 계약](https://claude.ai/artifact/S7a8YxTnxKkbaozhd1bKak)
- [P1 · 포인터 체이싱](https://claude.ai/artifact/Ty5w6rZBvMQvq9HshHrioj)
- [P2 · 캐시 라인 핑퐁](https://claude.ai/artifact/4eRSgG8qiGMuETFRabEa6P)
- [P3 · 내구성의 층계](https://claude.ai/artifact/LFFUJ2rLpchaPGsE3C9WBy)
- [P4 · 왕복 횟수의 지배](https://claude.ai/artifact/J2sdoLaUUJULfbc253r57V)
- [로드 밸런서는 SPOF가 아닌가? — 로드 밸런서 가용성](https://velog.io/@choco3193/%EB%A1%9C%EB%93%9C-%EB%B0%B8%EB%9F%B0%EC%84%9C%EB%8A%94-SPOF%EA%B0%80-%EC%95%84%EB%8B%8C%EA%B0%80-%EB%A1%9C%EB%93%9C-%EB%B0%B8%EB%9F%B0%EC%84%9C-%EA%B0%80%EC%9A%A9%EC%84%B1)
- [Chandra](https://github.com/datalab-to/chandra)
- [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf)
- [Tesseract](https://github.com/tesseract-ocr/tesseract)

### 학습 노트의 추가 참고 문헌

아래 링크는 저장소의 메인 문서에서 옮긴 참고 목록이다. 개별 외부 문헌의 내용과 현재 접속 여부는 별도로 검증하지 않았다.

#### Rate Limiting
- [Circuit Breaker Algorithm](https://martinfowler.com/bliki/CircuitBreaker.html)
- [Uber Rate Limiter](https://github.com/uber-go/ratelimit/blob/master/ratelimit.go)


#### Consistent Hashing
- [Consistent Hashing](https://tom-e-white.com/2007/11/consistent-hashing.html)
- [CS168: Introduction and Consistent Hashing:](http://theory.stanford.edu/~tim/s16/l/l1.pdf)
- [Apache Cassandra](http://www.cs.cornell.edu/Projects/ladis2009/papers/Lakshman-ladis2009.PDF)
- [Scaling Discord](https://blog.discord.com/scaling-elixir-f9b8e1e7c29b)
- [Google Maglev](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/44824.pdf)


#### Key-Value Store
- [Amazon Dynamo](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)
- [Cassandra Architecture](https://docs.datastax.com/en/archived/cassandra/3.0/cassandra/architecture/archIntro.html)
- [Google BigTable Architecture](https://static.googleusercontent.com/media/research.google.com/en//archive/bigtable-osdi06.pdf)
- [Amazon Dynamo DB Internals](https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html)
- [Design Patterns in Amazon Dynamo DB](https://www.youtube.com/watch?v=HaEPXoXVf2k)
- [Internals of Amazon Dynamo DB](https://www.youtube.com/watch?v=yvBR71D0nAQ)


#### Unique-ID Generator
- [Ticket Servers: Distributed Unique Primary Keys on the Cheap](https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap)
- [Snowflake](https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake.html)


#### Web Crawler
- [Web Crawling](http://infolab.stanford.edu/~olston/publications/crawling_survey.pdf)
- [Google Dynamic Rendering](https://developers.google.com/search/docs/guides/dynamic-rendering)


#### Chat Systems
- [How Discord stores billions of messages](https://discord.com/blog/how-discord-stores-billions-of-messages)
- [Flannel: An Application-Level Edge Cache to Make Slack Scale](https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale/)


#### Search Autocomplete
- [How We Built Prefixy](https://medium.com/@prefixyteam/how-we-built-prefixy-a-scalable-prefix-search-service-for-powering-autocomplete-c20f98e2eff1)
- [Prefix Hash Tree](https://people.eecs.berkeley.edu/~sylvia/papers/pht.pdf)


#### Youtube
- [YouTube Architecture](http://highscalability.com/youtube-architecture)
- [YouTube scalability 2012](https://www.youtube.com/watch?v=w5WVu624fY8)
- [Transcoding Videos at Scale](https://www.egnyte.com/blog/2018/12/transcoding-how-we-serve-videos-at-scale/)
- [Facebook Video Broadcasting](https://engineering.fb.com/ios/under-the-hood-broadcasting-live-video-to-millions/)
- [Netflix Video Encoding at Scale](https://netflixtechblog.com/high-quality-video-encoding-at-scale-d159db052746)
- [Netflix Shot based encoding](https://netflixtechblog.com/optimized-shot-based-encodes-now-streaming-4b9464204830)


#### Google Drive
- [Differential Synchronization](https://neil.fraser.name/writing/sync/)
- [Differential Synchronization Video](https://www.youtube.com/watch?v=S2Hp_1jqpY8)
- [How We’ve Scaled Dropbox](https://www.youtube.com/watch?v=PE4gwstWhmc&feature=youtu.be)
