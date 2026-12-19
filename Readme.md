# 대규모 시스템 설계 기초

[장별 해설](docs/ko/README.md)　·　[장애 분석 실습](docs/ko/cases.md)　·　[시스템 설계 온톨로지](ontology/README.md)　·　[지표 사전](ontology/metrics.md)　·　[검색용 HTML](docs/ko/index.html)

**결제사가 승인한 직후 연결이 끊겼다. 같은 주문을 다시 결제해도 될까?**

응답이 없다는 사실만으로 승인 실패를 판단할 수 없다. 기존 결제 시도를 미확정으로 기록하고, 결제사 거래 내역과 내부 원장을 대조한다. 재시도가 필요하다면 결제사가 같은 멱등 키로 중복 승인을 방지하는 기간부터 확인한다.

[결제 설계와 대안](docs/ko/chapters/26.md) → [응답 유실과 웹훅 중복 재현](docs/ko/cases.md#pay) → [미확정 거래 수 계산](ontology/metrics.md#s-unknown)

## 증상에서 원인 찾기

| 관측한 현상 | 먼저 확인할 사항 | 관련 설계 |
| --- | --- | --- |
| [소비 지연이 0인데 알림을 못 받았다](docs/ko/cases.md#notify) | 발송 대상 ID와 발송 업체가 전달을 확인한 ID의 차이 | [알림](docs/ko/chapters/10.md) · [메시지 큐](docs/ko/chapters/19.md) |
| [이틀 중 하루만 예약됐다](docs/ko/cases.md#booking) | 날짜별 재고 갱신과 예약 확정을 같은 트랜잭션에서 처리했는지 | [호텔 예약](docs/ko/chapters/22.md) · [원자성](ontology/concepts.md#s-atomic) |
| [초당 100건이 한도인데 119건을 처리했다](docs/ko/chapters/rate.md) | 기준이 임의의 1초인지, 토큰의 평균 충전 속도인지 | [처리율 제한](docs/ko/chapters/04.md) · [시간 구간 집계](ontology/concepts.md#s-window) |
| [서버를 늘렸는데 주문 조회가 더 느려졌다](docs/ko/chapters/01.md) | 요청 대기와 DB 연결 대기가 각각 얼마나 늘었는지 | [규모 추정](docs/ko/chapters/02.md) · [부하 분산](docs/ko/chapters/lb.md) |
| [문서 변환은 빨라졌지만 금액이 틀린다](docs/ko/cases.md#pdf) | 문자를 잘못 읽었는지, 표의 다른 열에서 값을 가져왔는지 | [PDF 추출](docs/ko/chapters/ocr.md) · [정확도 비교](docs/ko/chapters/eval.md) |

## 먼저 풀어 볼 문제

> 복제본 3개 중 2개에 쓰고 2개에서 읽는다. 두 집합은 반드시 겹친다. 이 조건만으로 연속해서 읽은 값이 버전 8에서 7로 돌아가는 일을 막을 수 있을까?

쓰기 요청이 복제본 하나에만 도착한 뒤 중단된 경우를 생각해 보자. 첫 조회에 그 복제본이 포함되고 다음 조회에서는 빠질 수 있다. [6장 해설](docs/ko/chapters/06.md)과 [실행 예제](tools/examples.py)에서 읽기 복구 전후를 비교할 수 있다.

## 목차 읽는 법

『가상 면접 사례로 배우는 대규모 시스템 설계 기초』 한국어판 순서로 정리했다. 각 장에 설계 질문과 대안, 처리 과정, 실패 사례, 검증 절차를 담았다. 영문 노트의 16번부터는 한국어판 2권이다. 1권 16장에는 별도의 복습 과제를 실었다.

## 1권 · 설계 원칙과 서비스 사례

| 구분 | 한국어 해설 | 설계 질문 | 원문 |
| --- | --- | --- | --- |
| 1권 1장 | [사용자 수에 따른 규모 확장성](docs/ko/chapters/01.md) | 웹 서버를 늘렸는데 왜 주문 조회는 여전히 느릴까? | [영문 01](01.%20Scaling/Readme.md) |
| 1권 2장 | [개략적인 규모 추정](docs/ko/chapters/02.md) | 하루 2천만 건을 처리하려면 서버와 저장 공간이 얼마나 필요할까? | [영문 02](02.%20Back%20Of%20the%20Envelope%20Estimation/Readme.md) |
| 1권 3장 | [시스템 설계 면접 공략법](docs/ko/chapters/03.md) | 45분 안에 설계의 범위와 기술 선택의 근거를 어떻게 설명할까? | [영문 03](03.%20System%20Design%20Framework/Readme.md) |
| 1권 4장 | [처리율 제한 장치의 설계](docs/ko/chapters/04.md) | 초당 100건을 허용했는데 1초 동안 119건이 통과했다면 오류일까? | [영문 04](04.%20Rate%20Limiter/Readme.md) |
| 1권 5장 | [안정 해시 설계](docs/ko/chapters/05.md) | 서버를 한 대 추가할 때 어떤 키만 옮기면 될까? | [영문 05](05.%20Consistent%20Hashing/Readme.md) |
| 1권 6장 | [키-값 저장소 설계](docs/ko/chapters/06.md) | 복제본 세 개 중 두 개에서 값을 읽으면 항상 최신 데이터일까? | [영문 06](06.%20Key-Value%20Store/Readme.md) |
| 1권 7장 | [분산 시스템을 위한 유일 ID 생성기 설계](docs/ko/chapters/07.md) | 서버마다 독립적으로 64비트 ID를 발급하면서 중복을 피하려면? | [영문 07](07.%20Unique-Id%20Generator/Readme.md) |
| 1권 8장 | [URL 단축기 설계](docs/ko/chapters/08.md) | 짧은 주소를 얼마나 길게 만들어야 하고, 나중에 목적지를 바꿀 수 있을까? | [영문 08](08.%20URL%20Shortener/Readme.md) |
| 1권 9장 | [웹 크롤러 설계](docs/ko/chapters/09.md) | 응답이 느린 사이트 때문에 다른 사이트의 수집까지 늦어지지 않게 하려면? | [영문 09](09.%20Web%20Crawler/Readme.md) |
| 1권 10장 | [알림 시스템 설계](docs/ko/chapters/10.md) | 메시지 큐에 남은 작업이 없는데도 알림을 받지 못한 사용자는 어떻게 찾을까? | [영문 10](10.%20Notification%20System/Readme.md) |
| 1권 11장 | [뉴스 피드 시스템 설계](docs/ko/chapters/11.md) | 팔로워가 많은 계정의 글도 발행 즉시 모든 팔로워의 피드에 넣어야 할까? | [영문 11](11.%20News%20Feed%20System/Readme.md) |
| 1권 12장 | [채팅 시스템 설계](docs/ko/chapters/12.md) | 휴대전화와 PC가 서로 다른 시점에 재접속하면 어디서부터 메시지를 받아야 할까? | [영문 12](12.%20Chat%20System/Readme.md) |
| 1권 13장 | [검색어 자동완성 시스템](docs/ko/chapters/13.md) | 한 글자만 입력해도 인기 검색어 다섯 개를 빠르게 보여 주려면? | [영문 13](13.%20Search%20Autocomplete/Readme.md) |
| 1권 14장 | [유튜브 설계](docs/ko/chapters/14.md) | 동영상을 잘게 나누면 업로드와 재생이 모두 빨라질까? | [영문 14](14.%20Youtube/Readme.md) |
| 1권 15장 | [구글 드라이브 설계](docs/ko/chapters/15.md) | 파일 앞부분에 한 줄을 삽입했는데 왜 파일 전체를 다시 전송할까? | [영문 15](15.%20Google%20Drive/Readme.md) |
| 1권 16장 | [배움은 계속된다](docs/ko/chapters/end.md) | 설계할 때 세운 가정이 실제 환경에서도 맞는지 어떻게 확인할까? | 복습 |

## 2권 · 분산 시스템 설계

| 구분 | 한국어 해설 | 설계 질문 | 원문 |
| --- | --- | --- | --- |
| 2권 1장 | [근접성 서비스](docs/ko/chapters/16.md) | 검색 반경 안에 있는데도 길 건너 가게가 검색되지 않는 이유는 무엇일까? | [영문 16](16.%20Proximity%20Service/Readme.md) |
| 2권 2장 | [주변 친구](docs/ko/chapters/17.md) | 친구가 위치 공유를 껐는데 이전 위치가 다시 표시되는 일을 어떻게 막을까? | [영문 17](17.%20Nearby%20Friends/README.md) |
| 2권 3장 | [구글 맵](docs/ko/chapters/18.md) | 도로 한 구간이 통제되면 어떤 사용자의 경로를 다시 계산해야 할까? | [영문 18](18.%20Google%20Maps/README.md) |
| 2권 4장 | [분산 메시지 큐](docs/ko/chapters/19.md) | 소비자가 DB에 반영한 직후 중단되면 같은 메시지를 다시 처리해도 될까? | [영문 19](19.%20Distributed%20Message%20Queue/README.md) |
| 2권 5장 | [지표 모니터링 및 경보 시스템](docs/ko/chapters/20.md) | 요청이 0건인 상황과 지표 수집이 중단된 상황을 어떻게 구분할까? | [영문 20](20.%20Metrics%20Monitoring%20and%20Alerting%20System/README.md) |
| 2권 6장 | [광고 클릭 이벤트 집계](docs/ko/chapters/21.md) | 자정 직전 클릭이 다음 날 두 번 도착했다면 어느 날짜에 몇 건을 반영할까? | [영문 21](21.%20Ad%20Click%20Event%20Aggregation/README.md) |
| 2권 7장 | [호텔 예약 시스템](docs/ko/chapters/22.md) | 여러 날을 예약할 때 마지막 하루만 매진됐다면 나머지 날짜의 객실은 어떻게 처리할까? | [영문 22](22.%20Hotel%20Reservation%20System/README.md) |
| 2권 8장 | [분산 이메일 서비스](docs/ko/chapters/23.md) | 대용량 메일을 여러 명에게 보냈는데 한 명만 전송에 실패하면 누구에게 다시 보내야 할까? | [영문 23](23.%20Distributed%20Email%20Service/README.md) |
| 2권 9장 | [S3와 유사한 객체 저장소](docs/ko/chapters/24.md) | 대용량 파일을 올리다 연결이 끊겨도 이전 버전을 온전히 제공하려면 어떻게 해야 할까? | [영문 24](24.%20S3-like%20Object%20Storage/README.md) |
| 2권 10장 | [실시간 게임 순위표](docs/ko/chapters/25.md) | 사용자별로 순위표를 나누면 전체 상위 10명과 내 순위를 어떻게 구할까? | [영문 25](25.%20Real-time%20Gaming%20Leaderboard/README.md) |
| 2권 11장 | [결제 시스템](docs/ko/chapters/26.md) | 결제사에 승인 요청을 보낸 뒤 응답이 끊기면 새로 결제를 요청해도 될까? | [영문 26](26.%20Payment%20System/README.md) |
| 2권 12장 | [전자 지갑](docs/ko/chapters/27.md) | 서로 다른 샤드에 있는 지갑 사이에서 출금은 끝났지만 입금 응답이 없으면 어떻게 복구할까? | [영문 27](27.%20%20Digital%20Wallet/README.md) |
| 2권 13장 | [증권 거래소](docs/ko/chapters/28.md) | 주문 처리 중 장애가 발생해도 복구 전과 같은 체결 결과를 얻으려면 무엇을 기록해야 할까? | [영문 28](28.%20Stock%20Exchange/README.md) |

## 장애 대응과 성능 실험

| 구분 | 실험과 비교 | 확인할 지표 |
| --- | --- | --- |
| 운영 사례 | [로드 밸런서 장애와 트래픽 전환](docs/ko/chapters/lb.md) | [서비스 복구 시간](ontology/metrics.md#s-rto) · [요청 성공률](ontology/metrics.md#s-availability) |
| 실험 1 | [포인터 추적으로 측정한 메모리 접근 시간](docs/ko/chapters/p1.md) | [메모리 접근 시간](ontology/metrics.md#s-access) |
| 실험 2 | [스레드 간 경합과 캐시 라인의 거짓 공유](docs/ko/chapters/p2.md) | [처리량](ontology/metrics.md#s-persec) |
| 실험 3 | [디스크 쓰기 지연과 데이터 내구성](docs/ko/chapters/p3.md) | [p99 응답 시간](ontology/metrics.md#s-p99) · [처리량](ontology/metrics.md#s-persec) |
| 실험 4 | [네트워크 왕복 횟수와 일괄 조회](docs/ko/chapters/p4.md) | [p99 응답 시간](ontology/metrics.md#s-p99) · [전송량](ontology/metrics.md#s-bytes) |
| 실험 5 | [초당 100건을 제한하는 다섯 가지 방식](docs/ko/chapters/rate.md) | [초당 요청 수](ontology/metrics.md#s-qps) |
| 실험 6 | [영상 인코딩 작업을 나누는 기준과 전송 비용](docs/ko/chapters/video.md) | [전송량](ontology/metrics.md#s-bytes) · [첫 프레임 재생 시간](ontology/metrics.md#s-latency-start) · [처리량](ontology/metrics.md#s-persec) |
| 실험 7 | [파일 편집 방식에 따른 재전송량과 버전 관리](docs/ko/chapters/drive.md) | [전송량](ontology/metrics.md#s-bytes) · [불일치 건수](ontology/metrics.md#s-ismatch) |

## 문서 추출과 OCR

| 구분 | 실험과 비교 | 확인할 지표 |
| --- | --- | --- |
| OCR 1 | [PDF 유형에 맞는 문서 추출 도구 선택](docs/ko/chapters/ocr.md) | [필드 일치율](ontology/metrics.md#s-exact) · [문자 오류율](ontology/metrics.md#s-cer) |
| OCR 2 | [OpenDataLoader PDF로 문서 구조와 좌표 추출](docs/ko/chapters/odl.md) | [처리량](ontology/metrics.md#s-persec) · [필드 일치율](ontology/metrics.md#s-exact) |
| OCR 3 | [Tesseract OCR로 한글과 영어 인식](docs/ko/chapters/tess.md) | [문자 오류율](ontology/metrics.md#s-cer) · [필드 일치율](ontology/metrics.md#s-exact) |
| OCR 4 | [Chandra OCR로 표와 필기 추출](docs/ko/chapters/cha.md) | [필드 일치율](ontology/metrics.md#s-exact) · [p99 응답 시간](ontology/metrics.md#s-p99) |
| OCR 5 | [같은 문서로 추출 정확도와 처리 비용 비교](docs/ko/chapters/eval.md) | [문자 오류율](ontology/metrics.md#s-cer) · [필드 일치율](ontology/metrics.md#s-exact) · [처리량](ontology/metrics.md#s-persec) · [p95 처리 시간](ontology/metrics.md#s-p95) |


## 활용 방법

[검색용 HTML](docs/ko/index.html)을 내려받아 브라우저에서 열면 본문과 개념, 지표를 오가며 검색할 수 있다. 영어 용어와 약어로도 검색할 수 있다.

Python 3.9 이상에서 아래 명령을 실행하면 같은 개념이 쓰이는 장과 검증 기준을 찾거나, 네 가지 설계 사례를 직접 시험할 수 있다.

```sh
python3 tools/notes.py query 멱등성
python3 tools/notes.py path 재시도 원자성
python3 tools/examples.py
```

[영문 노트 원본](https://github.com/liquidslr/system-design-notes) · [책과 참고 문헌](docs/ko/references.md) · [온톨로지 데이터와 편집 방법](ontology/README.md#maintain)

[System Design Interview, Volumes 1 and 2](https://bytebytego.com/courses/system-design-interview) · The English chapters and illustrations are available in the numbered directories above.

<!-- Generated by tools/notes.py. Edit docs/ko/data or the templates. -->
