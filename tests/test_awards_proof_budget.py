"""The awards proof step must finish inside the caller's timeout budget."""

import time

from scripts import promote_awards_official_proofs as proofs

TABLE = (
    "| 연도 | 시상식 | 부문 | 작품 | 결과 | 상태 | 근거(공식) | 비고 |\n"
    "|---:|---|---|---|---|---|---|---|\n"
    "| 2025 | 대종상 | 여자 신인연기상 | *작품* | 수상 | 검증불가(공식 근거 링크 미확보) |  |  |\n"
    "| 2025 | 춘사국제영화제 | 신인여우상 | *작품* | 수상 | 검증불가(공식 근거 링크 미확보) |  |  |\n"
)


def test_slow_official_sites_stop_at_the_time_budget(tmp_path, monkeypatch):
    target = tmp_path / "awards.md"
    target.write_text(TABLE, encoding="utf-8")
    hints = tmp_path / "awards-url-hints.json"
    hints.write_text(
        '{"대종상": ["https://daejong.or.kr/"], "춘사국제영화제": ["https://www.chunsa.kr/"]}',
        encoding="utf-8",
    )
    monkeypatch.setattr(proofs, "AWARDS_PATH", str(target))
    monkeypatch.setattr(proofs, "HINTS_PATH", str(hints))
    monkeypatch.setattr(proofs, "CACHE_PATH", str(tmp_path / "missing-cache.json"))
    monkeypatch.setattr(proofs, "BUDGET_SECONDS", 1.0)
    monkeypatch.setattr(proofs, "MAX_PAGES", 500)

    class Page:
        text = "<html><body>no matching award notice</body></html>"

        def raise_for_status(self):
            return None

    calls = []

    def slow_get(url, headers=None, timeout=None):
        calls.append(timeout)
        time.sleep(0.3)
        return Page()

    monkeypatch.setattr(proofs.requests, "get", slow_get)

    started = time.time()
    assert proofs.main() == 0
    elapsed = time.time() - started

    # The step gives up on its own well before the caller's `timeout 90` and
    # never sleeps past the remaining budget.
    assert elapsed < 5
    assert all(t is not None and t <= 1.0 for t in calls)
    assert target.read_text(encoding="utf-8") == TABLE
