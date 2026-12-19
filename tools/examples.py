"""시스템 설계의 반례 네 가지. python3 tools/examples.py 로 실행한다.

정해진 순서의 요청과 장애를 메모리에서 재현한다. SQLite는 트랜잭션과
제약 조건만 검증한다. 실제 서비스의 동시성, 복제 지연, 장애 복구 성능은
운영 환경과 같은 구성에서 별도로 시험해야 한다.
"""

import sqlite3
import unittest
from collections import Counter, deque


class DesignExamples(unittest.TestCase):
    def database(self):
        """각 시험에 독립된 메모리 DB를 할당한다."""
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.execute("PRAGMA temp_store = MEMORY")
        return db

    def test_04_window_boundary(self):
        """1권 4장 · 190 ms 동안 고정 윈도우는 200건, 이동 로그는 100건을 승인한다."""
        fixed, recent = Counter(), deque()
        accepted = 0
        for now in [900] * 100 + [1090] * 100:
            second = now // 1000
            if fixed[second] < 100:
                fixed[second] += 1

            # 직전 1초의 승인 시각만 남긴다. 같은 시각의 요청도 각각 센다.
            while recent and recent[0] <= now - 1000:
                recent.popleft()
            if len(recent) < 100:
                recent.append(now)
                accepted += 1

        self.assertEqual(sum(fixed.values()), 200)
        self.assertEqual(accepted, 100)

    def test_06_read_quorum(self):
        """1권 6장 · 정족수가 겹쳐도 완료 전 쓰기를 읽으면 다음 조회에서 버전이 낮아질 수 있다."""
        def read_twice(repair):
            # N=3, R=W=2. 버전 7은 쓰기가 끝났고 8은 A에만 반영됐다.
            versions = {"A": 8, "B": 7, "C": 7}
            results = []
            for pair in [("A", "B"), ("B", "C")]:
                latest = max(versions[node] for node in pair)
                if repair:
                    # 단일 작성자 모델에서 응답 전에 두 복제본에 최신 버전을 기록한다.
                    for node in pair:
                        versions[node] = latest
                results.append(latest)
            return results

        self.assertEqual(read_twice(repair=False), [8, 7])
        self.assertEqual(read_twice(repair=True), [8, 8])

    def test_19_redelivery(self):
        """2권 4장 · DB 커밋과 오프셋 저장 사이에 중단돼도 같은 이벤트는 한 번만 적립한다."""
        def replay(deduplicate, crash_before_commit):
            db = self.database()
            db.execute("CREATE TABLE processed (event_id TEXT PRIMARY KEY)")
            db.execute("CREATE TABLE ledger (points INTEGER NOT NULL)")
            offset = 41
            for attempt in range(2):
                self.assertEqual(offset, 41)
                try:
                    with db:
                        apply_reward = True
                        if deduplicate:
                            apply_reward = db.execute(
                                "INSERT INTO processed VALUES (?) ON CONFLICT(event_id) DO NOTHING",
                                ("reward-7",),
                            ).rowcount == 1
                        if apply_reward:
                            db.execute("INSERT INTO ledger VALUES (500)")
                        if attempt == 0 and crash_before_commit:
                            raise InterruptedError
                except InterruptedError:
                    continue  # 이력과 적립을 함께 롤백한다.
                if attempt == 0:
                    continue  # 커밋 후 오프셋을 저장하기 전에 중단된다.
                offset += 1
            points = db.execute("SELECT SUM(points) FROM ledger").fetchone()[0]
            count = db.execute("SELECT COUNT(*) FROM processed").fetchone()[0]
            return points, count, offset

        self.assertEqual(replay(False, crash_before_commit=False), (1000, 0, 42))
        for before in (True, False):
            self.assertEqual(replay(True, crash_before_commit=before), (500, 1, 42))

    def test_22_reservation(self):
        """2권 7장 · 연박 중 하루라도 매진이면 전체를 롤백하고 만료 시각 이후의 확정을 거절한다."""
        db = self.database()
        db.executescript("""
            CREATE TABLE rooms (night INTEGER PRIMARY KEY, remaining INTEGER NOT NULL);
            INSERT INTO rooms VALUES (10, 2), (11, 1);
            CREATE TABLE booking (id INTEGER PRIMARY KEY, state TEXT, expires_at INTEGER);
        """)

        def hold(booking_id, atomic=True):
            with db:
                for night in (10, 11):
                    changed = db.execute(
                        "UPDATE rooms SET remaining = remaining - 1 WHERE night = ? AND remaining > 0",
                        (night,),
                    ).rowcount
                    if not changed:
                        raise ValueError("매진")
                    if not atomic:
                        db.commit()  # 잘못된 예시. 11일에 실패해도 10일 차감은 남는다.
                db.execute("INSERT INTO booking VALUES (?, 'held', 100)", (booking_id,))

        hold(1)
        with self.assertRaisesRegex(ValueError, "매진"):
            hold(2, atomic=False)
        stock = "SELECT remaining FROM rooms ORDER BY night"
        self.assertEqual(db.execute(stock).fetchall(), [(0,), (0,)])
        with db:
            db.execute("UPDATE rooms SET remaining = 1 WHERE night = 10")  # 초기 조건 복원
        with self.assertRaisesRegex(ValueError, "매진"):
            hold(2)
        self.assertEqual(db.execute(stock).fetchall(), [(1,), (0,)])

        # 만료 작업이 늦어지면 상태만 조회했을 때는 여전히 임시 배정으로 보인다.
        state = db.execute("SELECT state FROM booking WHERE id = 1").fetchone()[0]
        self.assertEqual(state, "held")
        confirm = (
            "UPDATE booking SET state = 'confirmed' "
            "WHERE id = ? AND state = 'held' AND expires_at > ?"
        )
        for now, expected in [(99, 1), (100, 0), (101, 0)]:
            with self.subTest(now=now):
                self.assertEqual(db.execute(confirm, (1, now)).rowcount, expected)
                self.assertEqual(db.execute(confirm, (1, now)).rowcount, 0)
                db.rollback()  # 다음 시각도 같은 임시 배정 상태에서 검증한다.


if __name__ == "__main__":
    unittest.main(verbosity=2)
