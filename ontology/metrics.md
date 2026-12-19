[개념과 관계](README.md) · [장별 목차](../docs/ko/README.md)

# 검증 지표

[p95 처리 시간](metrics.md#s-p95)　·　[p99 응답 시간](metrics.md#s-p99)　·　[p99.99 처리 시간](metrics.md#s-tail)　·　[가장 오래 대기한 작업의 대기 시간](metrics.md#s-lag)　·　[누락 건수](metrics.md#s-loss)　·　[메모리 접근 시간](metrics.md#s-access)　·　[문자 오류율](metrics.md#s-cer)　·　[미확정 거래 수](metrics.md#s-unknown)　·　[부하 편차](metrics.md#s-skew)　·　[불일치 건수](metrics.md#s-ismatch)　·　[서비스 복구 시간](metrics.md#s-rto)　·　[요청 성공률](metrics.md#s-availability)　·　[잠금 대기 시간](metrics.md#s-wait)　·　[재현율](metrics.md#s-recall)　·　[전송량](metrics.md#s-bytes)　·　[중복 반영 건수](metrics.md#s-dup)　·　[처리량](metrics.md#s-persec)　·　[첫 프레임 재생 시간](metrics.md#s-latency-start)　·　[초당 요청 수](metrics.md#s-qps)　·　[최신 상태 반영 시간](metrics.md#s-fresh)　·　[캐시 적중률](metrics.md#s-hit)　·　[필드 일치율](metrics.md#s-exact)　·　[활성 시계열 수](metrics.md#s-series)

<a name="s-p95"></a>

## p95 처리 시간

처리 시간 분포의 95번째 백분위수다. 문서 변환은 페이지별 소요 시간을 기준으로 비교한다.

> **주의할 점**　표본 수와 시간 초과 비율을 함께 확인한다. 초기 모델 적재 시간과 반복 실행 시간을 구분한다.

**적용 사례**　[같은 문서로 추출 정확도와 처리 비용 비교](../docs/ko/chapters/eval.md)

<a name="s-p99"></a>

## p99 응답 시간

관측 구간에 수집한 응답 시간의 99번째 백분위수다. 밀리초 단위로 기록한다.

> **주의할 점**　서버별 p99의 평균은 전체 p99가 아니다. 공통 구간의 히스토그램을 합치고 시간 초과 건수도 확인한다.

**적용 사례**　[사용자 수에 따른 규모 확장성](../docs/ko/chapters/01.md) · [개략적인 규모 추정](../docs/ko/chapters/02.md) · [시스템 설계 면접 공략법](../docs/ko/chapters/03.md) · [URL 단축기 설계](../docs/ko/chapters/08.md) · [뉴스 피드 시스템 설계](../docs/ko/chapters/11.md) · [검색어 자동완성 시스템](../docs/ko/chapters/13.md) · [배움은 계속된다](../docs/ko/chapters/end.md) · [근접성 서비스](../docs/ko/chapters/16.md) · [구글 맵](../docs/ko/chapters/18.md) · [지표 모니터링 및 경보 시스템](../docs/ko/chapters/20.md) · [디스크 쓰기 지연과 데이터 내구성](../docs/ko/chapters/p3.md) · [네트워크 왕복 횟수와 일괄 조회](../docs/ko/chapters/p4.md) · [Chandra OCR로 표와 필기 추출](../docs/ko/chapters/cha.md)

<a name="s-tail"></a>

## p99.99 처리 시간

처리 시간 분포의 99.99번째 백분위수다. 일부 주문에서만 발생하는 긴 지연을 살펴볼 때 사용한다.

> **주의할 점**　표본이 만 건뿐이면 최상위 한두 건에 크게 좌우된다. 요청 수와 측정 구간을 함께 표시한다.

**적용 사례**　[증권 거래소](../docs/ko/chapters/28.md)

<a name="s-lag"></a>

## 가장 오래 대기한 작업의 대기 시간

처리 대상 중 아직 끝나지 않은 가장 오래된 작업이 접수된 뒤 경과한 시간이다.

> **주의할 점**　예약 작업은 처리 가능 시각부터 잰다. 오프셋 차이로 구하는 소비 지연 건수와 단위가 다르다.

**적용 사례**　[웹 크롤러 설계](../docs/ko/chapters/09.md) · [알림 시스템 설계](../docs/ko/chapters/10.md) · [뉴스 피드 시스템 설계](../docs/ko/chapters/11.md) · [분산 메시지 큐](../docs/ko/chapters/19.md) · [분산 이메일 서비스](../docs/ko/chapters/23.md)

<a name="s-loss"></a>

## 누락 건수

마감 시점까지 완료돼야 하는 고유 ID 집합에서 완료 기록에 있는 ID를 제외하고 센다.

> **주의할 점**　취소·정책 제외·처리 중·상태 미확정을 구분한다. 집계 건수의 차이만 비교하면 중복으로 누락이 가려진다.

**적용 사례**　[알림 시스템 설계](../docs/ko/chapters/10.md) · [채팅 시스템 설계](../docs/ko/chapters/12.md) · [주변 친구](../docs/ko/chapters/17.md) · [분산 메시지 큐](../docs/ko/chapters/19.md) · [분산 이메일 서비스](../docs/ko/chapters/23.md)

<a name="s-access"></a>

## 메모리 접근 시간

앞선 읽기 결과가 있어야 다음 주소를 알 수 있는 실험에서 총 소요 시간을 접근 횟수로 나눈다.

> **주의할 점**　배열 크기, 접근 순서, 측정 반복 수와 장비를 기록한다. 순차 접근 평균과 직접 비교하기 어렵다.

**적용 사례**　[포인터 추적으로 측정한 메모리 접근 시간](../docs/ko/chapters/p1.md)

<a name="s-cer"></a>

## 문자 오류율

문자를 삽입·삭제·치환한 최소 횟수를 정답 문자 수로 나눈다.

> **주의할 점**　정규화와 공백 처리 기준을 고정한다. 정답이 빈 문자열이면 별도 평가하고 삽입이 많으면 100%를 넘을 수 있다.

**적용 사례**　[PDF 유형에 맞는 문서 추출 도구 선택](../docs/ko/chapters/ocr.md) · [Tesseract OCR로 한글과 영어 인식](../docs/ko/chapters/tess.md) · [같은 문서로 추출 정확도와 처리 비용 비교](../docs/ko/chapters/eval.md)

<a name="s-unknown"></a>

## 미확정 거래 수

응답 대기 기한이 지나도 최종 성공 또는 실패 여부를 확인하지 못한 거래 수다.

> **주의할 점**　실패로 일괄 처리하지 않는다. 미확정 상태로 남은 기간과 외부 조회 결과를 함께 확인한다.

**적용 사례**　[결제 시스템](../docs/ko/chapters/26.md) · [전자 지갑](../docs/ko/chapters/27.md)

<a name="s-skew"></a>

## 부하 편차

같은 시간에 노드별로 처리한 요청 수의 최댓값을 평균으로 나눈다.

> **주의할 점**　전체 요청이 0이면 계산하지 않는다. 처리 비용이 다른 요청이라면 CPU 시간과 바이트도 비교한다.

**적용 사례**　[안정 해시 설계](../docs/ko/chapters/05.md) · [실시간 게임 순위표](../docs/ko/chapters/25.md)

<a name="s-ismatch"></a>

## 불일치 건수

같은 기준 시점에 정답이나 기준 기록과 비교해 결과가 다르거나 빠진 항목 수다.

> **주의할 점**　금액은 통화별로 비교한다. 합계가 같아도 ID별 결과가 다를 수 있다.

**적용 사례**　[구글 드라이브 설계](../docs/ko/chapters/15.md) · [배움은 계속된다](../docs/ko/chapters/end.md) · [광고 클릭 이벤트 집계](../docs/ko/chapters/21.md) · [호텔 예약 시스템](../docs/ko/chapters/22.md) · [S3와 유사한 객체 저장소](../docs/ko/chapters/24.md) · [실시간 게임 순위표](../docs/ko/chapters/25.md) · [결제 시스템](../docs/ko/chapters/26.md) · [전자 지갑](../docs/ko/chapters/27.md) · [증권 거래소](../docs/ko/chapters/28.md) · [파일 편집 방식에 따른 재전송량과 버전 관리](../docs/ko/chapters/drive.md)

<a name="s-rto"></a>

## 서비스 복구 시간

장애 발생부터 서비스가 정상 기준을 다시 충족할 때까지 걸린 시간이다.

> **주의할 점**　장애 감지와 전환, 대기 작업 해소 시간을 구분한다. 복구 목표 시간인 RTO와 실측값을 대조한다.

**적용 사례**　[S3와 유사한 객체 저장소](../docs/ko/chapters/24.md) · [증권 거래소](../docs/ko/chapters/28.md) · [로드 밸런서 장애와 트래픽 전환](../docs/ko/chapters/lb.md)

<a name="s-availability"></a>

## 요청 성공률

정해진 시간 안에 정상 결과를 낸 요청 수를 전체 대상 요청 수로 나눈 비율이다.

> **주의할 점**　오류 응답과 시간 초과를 포함하고 테스트 요청과 잘못된 입력의 처리 기준을 명시한다.

**적용 사례**　[사용자 수에 따른 규모 확장성](../docs/ko/chapters/01.md) · [시스템 설계 면접 공략법](../docs/ko/chapters/03.md) · [처리율 제한 장치의 설계](../docs/ko/chapters/04.md) · [키-값 저장소 설계](../docs/ko/chapters/06.md) · [지표 모니터링 및 경보 시스템](../docs/ko/chapters/20.md) · [로드 밸런서 장애와 트래픽 전환](../docs/ko/chapters/lb.md)

<a name="s-wait"></a>

## 잠금 대기 시간

자원을 요청한 뒤 잠금을 획득할 때까지의 시간이다.

> **주의할 점**　중단되거나 시간 초과된 트랜잭션과 잠금을 실제 보유한 시간을 구분한다.

**적용 사례**　[호텔 예약 시스템](../docs/ko/chapters/22.md)

<a name="s-recall"></a>

## 재현율

정답 집합에서 실제로 찾은 항목의 비율이다.

> **주의할 점**　정답이 없는 질의는 별도로 분류한다. 잘못 포함한 결과를 보려면 정밀도도 확인한다.

**적용 사례**　[근접성 서비스](../docs/ko/chapters/16.md)

<a name="s-bytes"></a>

## 전송량

한 작업을 마칠 때까지 재전송을 포함해 실제로 보낸 바이트 수를 합산한다.

> **주의할 점**　원본 크기, 압축 후 크기, 청구 대상 전송량을 구분한다.

**적용 사례**　[개략적인 규모 추정](../docs/ko/chapters/02.md) · [안정 해시 설계](../docs/ko/chapters/05.md) · [유튜브 설계](../docs/ko/chapters/14.md) · [구글 드라이브 설계](../docs/ko/chapters/15.md) · [S3와 유사한 객체 저장소](../docs/ko/chapters/24.md) · [네트워크 왕복 횟수와 일괄 조회](../docs/ko/chapters/p4.md) · [영상 인코딩 작업을 나누는 기준과 전송 비용](../docs/ko/chapters/video.md) · [파일 편집 방식에 따른 재전송량과 버전 관리](../docs/ko/chapters/drive.md)

<a name="s-dup"></a>

## 중복 반영 건수

업무 키별로 허용 횟수를 넘겨 실제 반영된 건수를 더한다.

> **주의할 점**　재시도 횟수와 실제 반영 횟수를 구분한다. 여러 차례 허용된 부분 취소는 작업별로 비교한다.

**적용 사례**　[분산 시스템을 위한 유일 ID 생성기 설계](../docs/ko/chapters/07.md) · [웹 크롤러 설계](../docs/ko/chapters/09.md) · [알림 시스템 설계](../docs/ko/chapters/10.md) · [채팅 시스템 설계](../docs/ko/chapters/12.md) · [분산 메시지 큐](../docs/ko/chapters/19.md) · [광고 클릭 이벤트 집계](../docs/ko/chapters/21.md) · [호텔 예약 시스템](../docs/ko/chapters/22.md) · [결제 시스템](../docs/ko/chapters/26.md) · [전자 지갑](../docs/ko/chapters/27.md)

<a name="s-persec"></a>

## 처리량

같은 조건에서 최종 완료한 작업 수를 경과 시간(초)으로 나눈다.

> **주의할 점**　요청 접수와 처리 완료를 구분하고 병렬도, 자원 사용량, 오류율을 함께 기록한다.

**적용 사례**　[분산 시스템을 위한 유일 ID 생성기 설계](../docs/ko/chapters/07.md) · [유튜브 설계](../docs/ko/chapters/14.md) · [스레드 간 경합과 캐시 라인의 거짓 공유](../docs/ko/chapters/p2.md) · [디스크 쓰기 지연과 데이터 내구성](../docs/ko/chapters/p3.md) · [영상 인코딩 작업을 나누는 기준과 전송 비용](../docs/ko/chapters/video.md) · [OpenDataLoader PDF로 문서 구조와 좌표 추출](../docs/ko/chapters/odl.md) · [같은 문서로 추출 정확도와 처리 비용 비교](../docs/ko/chapters/eval.md)

<a name="s-latency-start"></a>

## 첫 프레임 재생 시간

재생을 요청하고 첫 프레임이 표시되기까지의 시간이다.

> **주의할 점**　재생을 시작하지 못한 요청 수와 재생 중 버퍼링 시간도 따로 기록한다.

**적용 사례**　[유튜브 설계](../docs/ko/chapters/14.md) · [영상 인코딩 작업을 나누는 기준과 전송 비용](../docs/ko/chapters/video.md)

<a name="s-qps"></a>

## 초당 요청 수

관측 기간의 요청 수를 경과 시간(초)으로 나눈다. 피크는 같은 길이의 구간끼리 비교한다.

> **주의할 점**　원 요청과 재시도, 허용과 거절 건수를 구분한다.

**적용 사례**　[개략적인 규모 추정](../docs/ko/chapters/02.md) · [처리율 제한 장치의 설계](../docs/ko/chapters/04.md) · [초당 100건을 제한하는 다섯 가지 방식](../docs/ko/chapters/rate.md)

<a name="s-fresh"></a>

## 최신 상태 반영 시간

변경을 확정한 시점부터 지정한 조회 경로에서 그 버전 이상을 확인할 때까지 걸린 시간이다.

> **주의할 점**　아직 보이지 않는 건을 빼면 지연이 과소평가된다. 미반영 건수를 따로 기록한다.

**적용 사례**　[키-값 저장소 설계](../docs/ko/chapters/06.md) · [뉴스 피드 시스템 설계](../docs/ko/chapters/11.md) · [채팅 시스템 설계](../docs/ko/chapters/12.md) · [검색어 자동완성 시스템](../docs/ko/chapters/13.md) · [구글 드라이브 설계](../docs/ko/chapters/15.md) · [주변 친구](../docs/ko/chapters/17.md) · [구글 맵](../docs/ko/chapters/18.md) · [광고 클릭 이벤트 집계](../docs/ko/chapters/21.md) · [분산 이메일 서비스](../docs/ko/chapters/23.md) · [실시간 게임 순위표](../docs/ko/chapters/25.md)

<a name="s-hit"></a>

## 캐시 적중률

캐시 조회 중 요청한 데이터를 캐시에서 반환한 비율이다.

> **주의할 점**　만료되거나 잘못된 값을 반환했는지 별도로 확인한다. 요청 수 기준과 전송량 기준의 비율이 다르다.

**적용 사례**　[URL 단축기 설계](../docs/ko/chapters/08.md) · [검색어 자동완성 시스템](../docs/ko/chapters/13.md) · [구글 맵](../docs/ko/chapters/18.md)

<a name="s-exact"></a>

## 필드 일치율

정답 필드 중 위치와 값이 모두 맞은 필드의 비율이다.

> **주의할 점**　누락한 필드와 잘못 추가한 필드를 따로 기록하고 금액·날짜·식별자는 항목별로 확인한다.

**적용 사례**　[PDF 유형에 맞는 문서 추출 도구 선택](../docs/ko/chapters/ocr.md) · [OpenDataLoader PDF로 문서 구조와 좌표 추출](../docs/ko/chapters/odl.md) · [Tesseract OCR로 한글과 영어 인식](../docs/ko/chapters/tess.md) · [Chandra OCR로 표와 필기 추출](../docs/ko/chapters/cha.md) · [같은 문서로 추출 정확도와 처리 비용 비교](../docs/ko/chapters/eval.md)

<a name="s-series"></a>

## 활성 시계열 수

관측 구간에 표본이 있는 지표 이름과 라벨 조합의 개수다.

> **주의할 점**　개별 요청 ID처럼 서로 다른 값이 많은 라벨은 시계열 수를 급격히 늘린다.

**적용 사례**　[지표 모니터링 및 경보 시스템](../docs/ko/chapters/20.md)

<!-- Generated by tools/notes.py. Edit docs/ko/data or the templates. -->
