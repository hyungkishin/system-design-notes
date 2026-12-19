# 참고 자료

[한국어 목차](./README.md) · [저장소 첫 화면](../../Readme.md)

## 책과 영문 노트

- [『가상 면접 사례로 배우는 대규모 시스템 설계 기초』 1권 목차](https://www.yes24.com/product/goods/103413340)
- [『가상 면접 사례로 배우는 대규모 시스템 설계 기초』 2권 목차](https://bnk.kpipa.or.kr/home/v3/addition/adiPromoMetaDataView02/seq_20231213163044434867)
- [System Design Interview · ByteByteGo](https://bytebytego.com/courses/system-design-interview) · [영문판 정보](https://www.goodreads.com/book/show/54109255-system-design-interview-an-insider-s-guide)
- [liquidslr의 영문 학습 노트](https://github.com/liquidslr/system-design-notes) · [기준 커밋 9d83887](https://github.com/hyungkishin/system-design-notes/tree/9d8388721e7231442763ad37398b8d82224aa68f) · [Pagefy](https://pagefy.io/system-design/system-design-interview-by-alex-xu)

한국어판의 장별 질문과 예시는 학습을 위해 새로 구성했다. 실험 자료에 적힌 측정 결과와 시뮬레이션 수치는 각 실험의 조건과 함께 표시했다. 제품 동작은 해당 버전의 공식 문서에서 확인할 수 있다.

## 실험과 문서 추출 자료

| 주제 | 원자료 | 해설에서 확인할 내용 |
| --- | --- | --- |
| [로드 밸런서 장애와 트래픽 전환](chapters/lb.md) | [Velog](https://velog.io/@choco3193/%EB%A1%9C%EB%93%9C-%EB%B0%B8%EB%9F%B0%EC%84%9C%EB%8A%94-SPOF%EA%B0%80-%EC%95%84%EB%8B%8C%EA%B0%80-%EB%A1%9C%EB%93%9C-%EB%B0%B8%EB%9F%B0%EC%84%9C-%EA%B0%80%EC%9A%A9%EC%84%B1) | 단일 장애 지점이 남는 구간과 전환 시 필요한 여유 용량 |
| [포인터 추적으로 측정한 메모리 접근 시간](chapters/p1.md) | [Claude 실험 자료](https://claude.ai/artifact/Ty5w6rZBvMQvq9HshHrioj) | 순차 접근과 임의 접근의 지연 차이 |
| [스레드 간 경합과 캐시 라인의 거짓 공유](chapters/p2.md) | [Claude 실험 자료](https://claude.ai/artifact/4eRSgG8qiGMuETFRabEa6P) | 같은 캐시 라인에 쓰는 스레드 간 경합 |
| [디스크 쓰기 지연과 데이터 내구성](chapters/p3.md) | [Claude 실험 자료](https://claude.ai/artifact/LFFUJ2rLpchaPGsE3C9WBy) | 쓰기 성공과 장애 이후의 복구 가능 범위 |
| [네트워크 왕복 횟수와 일괄 조회](chapters/p4.md) | [Claude 실험 자료](https://claude.ai/artifact/J2sdoLaUUJULfbc253r57V) | 순차 조회, 파이프라이닝, MGET의 왕복 횟수 |
| [초당 100건을 제한하는 다섯 가지 방식](chapters/rate.md) | [Claude 실험 자료](https://claude.ai/artifact/S7a8YxTnxKkbaozhd1bKak) | 초당 평균과 임의의 1초에 허용한 최대 건수 |
| [영상 인코딩 작업을 나누는 기준과 전송 비용](chapters/video.md) | [Claude 실험 자료](https://claude.ai/artifact/F8TuUa2imHLrURerVvv4Ao) | 작업 분할 단위에 따른 전체 완료 시간과 CPU 비용 |
| [파일 편집 방식에 따른 재전송량과 버전 관리](chapters/drive.md) | [Claude 실험 자료](https://claude.ai/artifact/1WjdgDWErvCwKniTEK3SwC) | 고정 크기 분할과 내용 기반 분할의 재전송량 |
| [OpenDataLoader PDF로 문서 구조와 좌표 추출](chapters/odl.md) | [GitHub](https://github.com/opendataloader-project/opendataloader-pdf) | 읽기 순서와 문서 구조, 좌표 |
| [Tesseract OCR로 한글과 영어 인식](chapters/tess.md) | [GitHub](https://github.com/tesseract-ocr/tesseract) | 언어 데이터와 페이지 분할 모드 |
| [Chandra OCR로 표와 필기 추출](chapters/cha.md) | [GitHub](https://github.com/datalab-to/chandra) | 표와 필기 추출 결과, 실행 환경 |

## 기술 문서와 원 논문

- [Google SRE · 분산 시스템을 모니터링할 때 살펴볼 지표](https://sre.google/sre-book/monitoring-distributed-systems/)
- [Prometheus · 히스토그램과 백분위수 계산](https://prometheus.io/docs/practices/histograms/)
- [AWS · 타임아웃과 재시도, 백오프와 지터](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [Amazon Dynamo · 데이터 분할과 복제, 버전 관리](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)
- [Jepsen · 선형 일관성의 정의와 적용 범위](https://jepsen.io/consistency/models/linearizable)
- [Apache Cassandra · 정족수 읽기와 읽기 복구](https://cassandra.apache.org/doc/latest/cassandra/managing/operating/read_repair.html)
- [etcd · 네트워크 분할과 다수 노드 장애](https://etcd.io/docs/v3.5/op-guide/failures/)
- [AWS · 트랜잭셔널 아웃박스와 중복 전송](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- [Apache Kafka · 로그, 복제와 메시지 전달 보장](https://kafka.apache.org/41/design/design/)
- [Apache Flink · 이벤트 시간과 워터마크](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/)
- [Apache Beam · 늦게 도착한 데이터의 처리](https://beam.apache.org/documentation/programming-guide/#watermarks-and-late-data)
- [PostgreSQL · 트랜잭션 격리 수준과 동시 갱신](https://www.postgresql.org/docs/current/transaction-iso.html)
- [Amazon S3 · 멀티파트 업로드의 시작과 완료](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html)
- [Stripe · 같은 결제 요청을 재시도하는 기준](https://docs.stripe.com/api/idempotent_requests)
- [Stripe · 웹훅의 중복과 도착 순서](https://docs.stripe.com/webhooks)
- [PostgreSQL · 쓰기 전 로그와 내구성](https://www.postgresql.org/docs/current/wal-intro.html)
- [Redis · 파이프라이닝과 네트워크 왕복](https://redis.io/docs/latest/develop/using-commands/pipelining/)

## 영문 노트에 수록된 참고 문헌

아래 목록에는 과거의 기술 블로그와 발표 자료가 포함돼 있다. 현재 제품의 설정과 한계는 버전에 따라 달라질 수 있다.

## Rate Limiting
- [Circuit Breaker Algorithm](https://martinfowler.com/bliki/CircuitBreaker.html)
- [Uber Rate Limiter](https://github.com/uber-go/ratelimit/blob/master/ratelimit.go)

## Consistent Hashing
- [Consistent Hashing](https://tom-e-white.com/2007/11/consistent-hashing.html)
- [CS168: Introduction and Consistent Hashing:](http://theory.stanford.edu/~tim/s16/l/l1.pdf)
- [Apache Cassandra](http://www.cs.cornell.edu/Projects/ladis2009/papers/Lakshman-ladis2009.PDF)
- [Scaling Discord](https://blog.discord.com/scaling-elixir-f9b8e1e7c29b)
- [Google Maglev](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/44824.pdf)

## Key-Value Store
- [Amazon Dynamo](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)
- [Cassandra Architecture](https://docs.datastax.com/en/archived/cassandra/3.0/cassandra/architecture/archIntro.html)
- [Google BigTable Architecture](https://static.googleusercontent.com/media/research.google.com/en//archive/bigtable-osdi06.pdf)
- [Amazon Dynamo DB Internals](https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html)
- [Design Patterns in Amazon Dynamo DB](https://www.youtube.com/watch?v=HaEPXoXVf2k)
- [Internals of Amazon Dynamo DB](https://www.youtube.com/watch?v=yvBR71D0nAQ)

## Unique-ID Generator
- [Ticket Servers: Distributed Unique Primary Keys on the Cheap](https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap)
- [Snowflake](https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake.html)

## Web Crawler
- [Web Crawling](http://infolab.stanford.edu/~olston/publications/crawling_survey.pdf)
- [Google Dynamic Rendering](https://developers.google.com/search/docs/guides/dynamic-rendering)

## Chat Systems
- [How Discord stores billions of messages](https://discord.com/blog/how-discord-stores-billions-of-messages)
- [Flannel: An Application-Level Edge Cache to Make Slack Scale](https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale/)

## Search Autocomplete
- [How We Built Prefixy](https://medium.com/@prefixyteam/how-we-built-prefixy-a-scalable-prefix-search-service-for-powering-autocomplete-c20f98e2eff1)
- [Prefix Hash Tree](https://people.eecs.berkeley.edu/~sylvia/papers/pht.pdf)

## YouTube
- [YouTube Architecture](http://highscalability.com/youtube-architecture)
- [YouTube scalability 2012](https://www.youtube.com/watch?v=w5WVu624fY8)
- [Transcoding Videos at Scale](https://www.egnyte.com/blog/2018/12/transcoding-how-we-serve-videos-at-scale/)
- [Facebook Video Broadcasting](https://engineering.fb.com/ios/under-the-hood-broadcasting-live-video-to-millions/)
- [Netflix Video Encoding at Scale](https://netflixtechblog.com/high-quality-video-encoding-at-scale-d159db052746)
- [Netflix Shot based encoding](https://netflixtechblog.com/optimized-shot-based-encodes-now-streaming-4b9464204830)

## Google Drive
- [Differential Synchronization](https://neil.fraser.name/writing/sync/)
- [Differential Synchronization Video](https://www.youtube.com/watch?v=S2Hp_1jqpY8)
- [How We’ve Scaled Dropbox](https://www.youtube.com/watch?v=PE4gwstWhmc&feature=youtu.be)
