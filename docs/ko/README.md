# 시스템 설계 질문과 해설

[첫 화면](../../Readme.md) · [장애 분석 실습](cases.md) · [개념으로 찾기](../../ontology/README.md) · [검색용 HTML](index.html) · [참고 문헌](references.md)

각 장의 질문에 먼저 답한 뒤, 선택한 방법이 어떤 상황에서 실패하는지 확인해 보자. 예를 들어 결제 처리에서는 성공 응답을 받은 시점, 원장에 기록한 시점, 결제사와 대사를 마친 시점이 다를 수 있다. 어떤 상태를 성공으로 집계할지 정해야 누락과 중복을 구분할 수 있다.

## 주제별로 읽기

| 주제 | 읽는 순서 | 확인할 내용 |
| --- | --- | --- |
| 한 번만 반영하기 | [메시지 큐](chapters/19.md) → [알림](chapters/10.md) → [결제](chapters/26.md) → [지갑](chapters/27.md) | 소비 위치를 저장해도 중복 실행을 막지 못하는 이유 |
| 응답 시간 줄이기 | [용량 산정](chapters/02.md) → [네트워크 왕복](chapters/p4.md) → [서버 확장](chapters/01.md) | 느린 구간을 구분할 지표와 증설 전에 할 실험 |
| 읽기와 쓰기 일치시키기 | [키-값 저장소](chapters/06.md) → [파일 동기화](chapters/15.md) → [버전 충돌](chapters/drive.md) | 복제본을 비교할 때 최신 값을 선택하는 기준 |
| 수집과 검색 품질 비교하기 | [크롤러](chapters/09.md) → [PDF 추출](chapters/ocr.md) → [평가](chapters/eval.md) → [자동완성](chapters/13.md) | 문서 누락, 추출 오류, 검색 순위 문제를 구분하는 방법 |

## 예시와 측정값의 구분

- **장별 예시**에는 계산에 사용한 가정을 적었다. 수치와 합격 기준은 상황에 맞춰 바꿔야 한다.
- **성능 실험**에는 원문에서 측정한 값과 시뮬레이션 결과를 구분했다. 장비나 입력 조건이 다르면 같은 배수가 나오지 않을 수 있다.
- **장애 분석 실습**은 가상의 기록을 사용한다. [실행 예제](../../tools/examples.py)는 표준 라이브러리로 재현 가능한 반례를 다룬다.

영문 저장소는 두 권의 장 번호를 이어서 매겼다. 영문 16번은 한국어판 2권 1장이다. 한국어판 1권 16장은 앞선 사례를 다시 검증하는 복습 과제로 구성했다.

## 1권 · 설계 원칙과 서비스 사례

| 구분 | 한국어 해설 | 설계 질문 | 원문 |
| --- | --- | --- | --- |
| <a name="s-01"></a>1권 1장 | [사용자 수에 따른 규모 확장성](chapters/01.md) | 웹 서버를 늘렸는데 왜 주문 조회는 여전히 느릴까? | [영문 01](../../01.%20Scaling/Readme.md) |
| <a name="s-02"></a>1권 2장 | [개략적인 규모 추정](chapters/02.md) | 하루 2천만 건을 처리하려면 서버와 저장 공간이 얼마나 필요할까? | [영문 02](../../02.%20Back%20Of%20the%20Envelope%20Estimation/Readme.md) |
| <a name="s-03"></a>1권 3장 | [시스템 설계 면접 공략법](chapters/03.md) | 45분 안에 설계의 범위와 기술 선택의 근거를 어떻게 설명할까? | [영문 03](../../03.%20System%20Design%20Framework/Readme.md) |
| <a name="s-04"></a>1권 4장 | [처리율 제한 장치의 설계](chapters/04.md) | 초당 100건을 허용했는데 1초 동안 119건이 통과했다면 오류일까? | [영문 04](../../04.%20Rate%20Limiter/Readme.md) |
| <a name="s-05"></a>1권 5장 | [안정 해시 설계](chapters/05.md) | 서버를 한 대 추가할 때 어떤 키만 옮기면 될까? | [영문 05](../../05.%20Consistent%20Hashing/Readme.md) |
| <a name="s-06"></a>1권 6장 | [키-값 저장소 설계](chapters/06.md) | 복제본 세 개 중 두 개에서 값을 읽으면 항상 최신 데이터일까? | [영문 06](../../06.%20Key-Value%20Store/Readme.md) |
| <a name="s-07"></a>1권 7장 | [분산 시스템을 위한 유일 ID 생성기 설계](chapters/07.md) | 서버마다 독립적으로 64비트 ID를 발급하면서 중복을 피하려면? | [영문 07](../../07.%20Unique-Id%20Generator/Readme.md) |
| <a name="s-08"></a>1권 8장 | [URL 단축기 설계](chapters/08.md) | 짧은 주소를 얼마나 길게 만들어야 하고, 나중에 목적지를 바꿀 수 있을까? | [영문 08](../../08.%20URL%20Shortener/Readme.md) |
| <a name="s-09"></a>1권 9장 | [웹 크롤러 설계](chapters/09.md) | 응답이 느린 사이트 때문에 다른 사이트의 수집까지 늦어지지 않게 하려면? | [영문 09](../../09.%20Web%20Crawler/Readme.md) |
| <a name="s-10"></a>1권 10장 | [알림 시스템 설계](chapters/10.md) | 메시지 큐에 남은 작업이 없는데도 알림을 받지 못한 사용자는 어떻게 찾을까? | [영문 10](../../10.%20Notification%20System/Readme.md) |
| <a name="s-11"></a>1권 11장 | [뉴스 피드 시스템 설계](chapters/11.md) | 팔로워가 많은 계정의 글도 발행 즉시 모든 팔로워의 피드에 넣어야 할까? | [영문 11](../../11.%20News%20Feed%20System/Readme.md) |
| <a name="s-12"></a>1권 12장 | [채팅 시스템 설계](chapters/12.md) | 휴대전화와 PC가 서로 다른 시점에 재접속하면 어디서부터 메시지를 받아야 할까? | [영문 12](../../12.%20Chat%20System/Readme.md) |
| <a name="s-13"></a>1권 13장 | [검색어 자동완성 시스템](chapters/13.md) | 한 글자만 입력해도 인기 검색어 다섯 개를 빠르게 보여 주려면? | [영문 13](../../13.%20Search%20Autocomplete/Readme.md) |
| <a name="s-14"></a>1권 14장 | [유튜브 설계](chapters/14.md) | 동영상을 잘게 나누면 업로드와 재생이 모두 빨라질까? | [영문 14](../../14.%20Youtube/Readme.md) |
| <a name="s-15"></a>1권 15장 | [구글 드라이브 설계](chapters/15.md) | 파일 앞부분에 한 줄을 삽입했는데 왜 파일 전체를 다시 전송할까? | [영문 15](../../15.%20Google%20Drive/Readme.md) |
| <a name="s-end"></a>1권 16장 | [배움은 계속된다](chapters/end.md) | 설계할 때 세운 가정이 실제 환경에서도 맞는지 어떻게 확인할까? | 복습 |

## 2권 · 분산 시스템 설계

| 구분 | 한국어 해설 | 설계 질문 | 원문 |
| --- | --- | --- | --- |
| <a name="s-16"></a>2권 1장 | [근접성 서비스](chapters/16.md) | 검색 반경 안에 있는데도 길 건너 가게가 검색되지 않는 이유는 무엇일까? | [영문 16](../../16.%20Proximity%20Service/Readme.md) |
| <a name="s-17"></a>2권 2장 | [주변 친구](chapters/17.md) | 친구가 위치 공유를 껐는데 이전 위치가 다시 표시되는 일을 어떻게 막을까? | [영문 17](../../17.%20Nearby%20Friends/README.md) |
| <a name="s-18"></a>2권 3장 | [구글 맵](chapters/18.md) | 도로 한 구간이 통제되면 어떤 사용자의 경로를 다시 계산해야 할까? | [영문 18](../../18.%20Google%20Maps/README.md) |
| <a name="s-19"></a>2권 4장 | [분산 메시지 큐](chapters/19.md) | 소비자가 DB에 반영한 직후 중단되면 같은 메시지를 다시 처리해도 될까? | [영문 19](../../19.%20Distributed%20Message%20Queue/README.md) |
| <a name="s-20"></a>2권 5장 | [지표 모니터링 및 경보 시스템](chapters/20.md) | 요청이 0건인 상황과 지표 수집이 중단된 상황을 어떻게 구분할까? | [영문 20](../../20.%20Metrics%20Monitoring%20and%20Alerting%20System/README.md) |
| <a name="s-21"></a>2권 6장 | [광고 클릭 이벤트 집계](chapters/21.md) | 자정 직전 클릭이 다음 날 두 번 도착했다면 어느 날짜에 몇 건을 반영할까? | [영문 21](../../21.%20Ad%20Click%20Event%20Aggregation/README.md) |
| <a name="s-22"></a>2권 7장 | [호텔 예약 시스템](chapters/22.md) | 여러 날을 예약할 때 마지막 하루만 매진됐다면 나머지 날짜의 객실은 어떻게 처리할까? | [영문 22](../../22.%20Hotel%20Reservation%20System/README.md) |
| <a name="s-23"></a>2권 8장 | [분산 이메일 서비스](chapters/23.md) | 대용량 메일을 여러 명에게 보냈는데 한 명만 전송에 실패하면 누구에게 다시 보내야 할까? | [영문 23](../../23.%20Distributed%20Email%20Service/README.md) |
| <a name="s-24"></a>2권 9장 | [S3와 유사한 객체 저장소](chapters/24.md) | 대용량 파일을 올리다 연결이 끊겨도 이전 버전을 온전히 제공하려면 어떻게 해야 할까? | [영문 24](../../24.%20S3-like%20Object%20Storage/README.md) |
| <a name="s-25"></a>2권 10장 | [실시간 게임 순위표](chapters/25.md) | 사용자별로 순위표를 나누면 전체 상위 10명과 내 순위를 어떻게 구할까? | [영문 25](../../25.%20Real-time%20Gaming%20Leaderboard/README.md) |
| <a name="s-26"></a>2권 11장 | [결제 시스템](chapters/26.md) | 결제사에 승인 요청을 보낸 뒤 응답이 끊기면 새로 결제를 요청해도 될까? | [영문 26](../../26.%20Payment%20System/README.md) |
| <a name="s-27"></a>2권 12장 | [전자 지갑](chapters/27.md) | 서로 다른 샤드에 있는 지갑 사이에서 출금은 끝났지만 입금 응답이 없으면 어떻게 복구할까? | [영문 27](../../27.%20%20Digital%20Wallet/README.md) |
| <a name="s-28"></a>2권 13장 | [증권 거래소](chapters/28.md) | 주문 처리 중 장애가 발생해도 복구 전과 같은 체결 결과를 얻으려면 무엇을 기록해야 할까? | [영문 28](../../28.%20Stock%20Exchange/README.md) |

## 장애 대응과 성능 실험

| 구분 | 실험과 비교 | 확인할 지표 |
| --- | --- | --- |
| <a name="s-lb"></a>운영 사례 | [로드 밸런서 장애와 트래픽 전환](chapters/lb.md) | [서비스 복구 시간](../../ontology/metrics.md#s-rto) · [요청 성공률](../../ontology/metrics.md#s-availability) |
| <a name="s-p1"></a>실험 1 | [포인터 추적으로 측정한 메모리 접근 시간](chapters/p1.md) | [메모리 접근 시간](../../ontology/metrics.md#s-access) |
| <a name="s-p2"></a>실험 2 | [스레드 간 경합과 캐시 라인의 거짓 공유](chapters/p2.md) | [처리량](../../ontology/metrics.md#s-persec) |
| <a name="s-p3"></a>실험 3 | [디스크 쓰기 지연과 데이터 내구성](chapters/p3.md) | [p99 응답 시간](../../ontology/metrics.md#s-p99) · [처리량](../../ontology/metrics.md#s-persec) |
| <a name="s-p4"></a>실험 4 | [네트워크 왕복 횟수와 일괄 조회](chapters/p4.md) | [p99 응답 시간](../../ontology/metrics.md#s-p99) · [전송량](../../ontology/metrics.md#s-bytes) |
| <a name="s-rate"></a>실험 5 | [초당 100건을 제한하는 다섯 가지 방식](chapters/rate.md) | [초당 요청 수](../../ontology/metrics.md#s-qps) |
| <a name="s-video"></a>실험 6 | [영상 인코딩 작업을 나누는 기준과 전송 비용](chapters/video.md) | [전송량](../../ontology/metrics.md#s-bytes) · [첫 프레임 재생 시간](../../ontology/metrics.md#s-latency-start) · [처리량](../../ontology/metrics.md#s-persec) |
| <a name="s-drive"></a>실험 7 | [파일 편집 방식에 따른 재전송량과 버전 관리](chapters/drive.md) | [전송량](../../ontology/metrics.md#s-bytes) · [불일치 건수](../../ontology/metrics.md#s-ismatch) |

## 문서 추출과 OCR

| 구분 | 실험과 비교 | 확인할 지표 |
| --- | --- | --- |
| <a name="s-ocr"></a>OCR 1 | [PDF 유형에 맞는 문서 추출 도구 선택](chapters/ocr.md) | [필드 일치율](../../ontology/metrics.md#s-exact) · [문자 오류율](../../ontology/metrics.md#s-cer) |
| <a name="s-odl"></a>OCR 2 | [OpenDataLoader PDF로 문서 구조와 좌표 추출](chapters/odl.md) | [처리량](../../ontology/metrics.md#s-persec) · [필드 일치율](../../ontology/metrics.md#s-exact) |
| <a name="s-tess"></a>OCR 3 | [Tesseract OCR로 한글과 영어 인식](chapters/tess.md) | [문자 오류율](../../ontology/metrics.md#s-cer) · [필드 일치율](../../ontology/metrics.md#s-exact) |
| <a name="s-cha"></a>OCR 4 | [Chandra OCR로 표와 필기 추출](chapters/cha.md) | [필드 일치율](../../ontology/metrics.md#s-exact) · [p99 응답 시간](../../ontology/metrics.md#s-p99) |
| <a name="s-eval"></a>OCR 5 | [같은 문서로 추출 정확도와 처리 비용 비교](chapters/eval.md) | [문자 오류율](../../ontology/metrics.md#s-cer) · [필드 일치율](../../ontology/metrics.md#s-exact) · [처리량](../../ontology/metrics.md#s-persec) · [p95 처리 시간](../../ontology/metrics.md#s-p95) |


[위로 돌아가기](README.md) · [설계 개념](../../ontology/concepts.md) · [검증 지표](../../ontology/metrics.md)

<!-- Generated by tools/notes.py. Edit docs/ko/data or the templates. -->
