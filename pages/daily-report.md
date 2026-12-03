# 데일리 리포트

> 갱신: 2026-12-03 21:59 (Asia/Seoul)

## 1) 최신 커밋

- 820d9f1 2026-12-03 21:50:10 +0900 fix: keep generated whitespace findings from blocking publication

## 2) 변경 파일(최근 커밋 기준)

- .dockerignore
- .env.example
- .github/AUTOMATION.md
- .github/ISSUE_TEMPLATE/bug_report.md
- .github/ISSUE_TEMPLATE/feature_request.md
- .github/PULL_REQUEST_TEMPLATE.md
- .github/workflows/automation-health.yml
- .github/workflows/ci.yml
- .github/workflows/collector-failover.yml
- .github/workflows/daily.yml
- .github/workflows/release.yml
- .gitignore
- .locks/daily-update.lock
- .makemd/fileCache.mdc
- .makemd/superstate.mdc
- .space/waypoints.json
- CHANGELOG.md
- CONTRIBUTING.md
- Dockerfile
- Makefile
- README.md
- VERSION
- config.yaml
- config/agency-sources.json
- config/allowlist-domains.txt
- config/automation-generated-files.txt
- config/awards-official-cache.json
- config/awards-url-hints.json
- config/brands-keywords.yml
- config/domain-grades.yml
- config/endorsement-brand-map.yml
- config/google-news-queries-broad.txt
- config/google-news-queries-i18n.txt
- config/google-news-queries-precise.txt
- config/google-news-queries.txt
- config/google-news-sites.txt
- config/magazine-rss.yml
- config/magazines-keywords.yml
- config/official-sources.json
- config/relevance-blacklist.txt
- config/work-registry.json
- config/works-keywords.yml
- config/youtube-channels.txt
- config/youtube-feeds.yml
- data/alternative_proofs.json
- data/alternative_proofs_missing.json
- data/content_gaps.json
- data/facts/awards.json
- data/facts/awards_official_watch.json
- data/facts/brands.json
- data/facts/claim-conflicts.json
- data/facts/discovered-domains.txt
- data/facts/discovered-works.json
- data/facts/evidence.json
- data/facts/fact_conflicts.json
- data/facts/future_candidates.json
- data/facts/official_platforms.json
- data/facts/profile.json
- data/facts/sources.json
- data/facts/verified-claims.json
- data/facts/work-evidence-status.json
- data/facts/works.json
- data/quarantine/legacy-alternative-proofs.json
- data/quarantine/reviewed-link-repairs.json
- data/quarantine/unverified-interviews.json
- data/reports/archive-progress.json
- data/reports/candidate-reviews.json
- data/reports/collectors/agency.json
- data/reports/collectors/archive.json
- data/reports/collectors/magazines.json
- data/reports/collectors/official-live.json
- data/reports/collectors/youtube.json
- data/reports/daily-status.json
- data/reports/evidence-queue.json
- data/reports/fast-task-state.json
- data/reports/heartbeat.json
- data/reports/link-checkpoints.json
- data/reports/manual-update-2026-10-12.json
- data/reports/measured-quality.json
- data/reports/preflight.json
- data/reports/remote-backup.json
- data/reports/retired-source-checkpoints.json
- data/reports/run-history.json
- data/reports/self_heal.json
- data/reports/source-checkpoints.json
- data/reports/watchdog.json
- data/reports/youtube-archive-progress.json
- data/reviewed_alternative_proofs.json
- data/skipped_links.json
- deploy/systemd/goyoonjung-wiki-backup.service
- deploy/systemd/goyoonjung-wiki-backup.timer
- deploy/systemd/goyoonjung-wiki-daily.service
- deploy/systemd/goyoonjung-wiki-daily.timer
- deploy/systemd/goyoonjung-wiki-sync.service
- deploy/systemd/goyoonjung-wiki-sync.timer
- deploy/systemd/goyounjung-preview-refresh.service
- deploy/systemd/goyounjung-preview-refresh.timer
- deploy/systemd/goyounjung-preview.service
- deploy/systemd/user/goyoonjung-wiki-watchdog.service
- deploy/systemd/user/goyoonjung-wiki-watchdog.timer
- docker-compose.yml
- docs/ARCHITECTURE.md
- docs/FINAL_100_POINT_ACHIEVEMENT.md
- docs/OPERATION_GUIDE.md
- docs/README.en.md
- docs/README.md
- docs/RELEASING.md
- docs/ROADMAP_EXECUTION.md
- docs/automation-deployment.md
- docs/content_map.md
- docs/content_schema.md
- docs/editorial_policy.md
- docs/enhanced-wiki-structure.md
- docs/goyoonjung-wiki-current-analysis.md
- docs/phase5-implementation-report.md
- docs/review-remediation.md
- docs/scoring.md
- docs/ultimate-wiki-roadmap.md
- docs/unmanned-collection-automation-roadmap.md
- docs/ux-automation-system.md

## 3) 오늘 실행 상태(news/2026-12-03.md)

## 실행 상태


## 4) 권장 체크

- 자동 09시 실행이 잘 됐는지(09:25 모니터 보고)
- 백로그 1개 전진 여부(pages/progress.md)
- 링크 건강검진 주간 실행(pages/link-health.md)

## 5) KPI 스냅샷

## Daily Metrics
- new_urls: 12
- landed_urls: 0
- duplicate_rate: 9.52% (2/21)
- collected_urls_by_source_grade (fact verification is separate):
  - S: 0
  - A: 12
  - B: 0

