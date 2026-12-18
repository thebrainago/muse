# TEST_REPORT — J0172

- Lệnh: `python3 -m unittest discover -s tests -v`
- Kết quả thật: **21/21 test đạt** (OK), thời gian 0.274s.
- Phạm vi: tứ trụ ngày neo + biên Lập Xuân 2024, thập thần, quan hệ can chi
  (hợp/xung/hình/xuyên), từng luật MP01–MP15 trên tứ trụ minh họa tự tạo,
  BH ví dụ tính tay, Fisher/Wilson giá trị đã biết, bootstrap tái lập seed,
  cổng đánh giá (tín hiệu cấy chỉ trong test + null trượt cổng), đăng ký
  trước chống sửa sau đăng ký, chia train/test tất định.

## Output nguyên văn

```
test_day_anchors (test_bazi.TestBazi.test_day_anchors) ... ok
test_day_rollover_23h (test_bazi.TestBazi.test_day_rollover_23h) ... ok
test_known_chart_2024_tet_noon (test_bazi.TestBazi.test_known_chart_2024_tet_noon) ... ok
test_lichun_2024 (test_bazi.TestBazi.test_lichun_2024) ... ok
test_month_branch_midyear (test_bazi.TestBazi.test_month_branch_midyear) ... ok
test_year_changes_at_lichun (test_bazi.TestBazi.test_year_changes_at_lichun) ... ok
test_relations (test_features_laws.TestFeatures.test_relations) ... ok
test_ten_gods (test_features_laws.TestFeatures.test_ten_gods) ... ok
test_each_law_fires_on_illustrative_chart (test_features_laws.TestLaws.test_each_law_fires_on_illustrative_chart) ... ok
test_mp15_needs_event_year (test_features_laws.TestLaws.test_mp15_needs_event_year) ... ok
test_root_and_kho_features (test_features_laws.TestLaws.test_root_and_kho_features) ... ok
test_some_laws_do_not_fire (test_features_laws.TestLaws.test_some_laws_do_not_fire) ... ok
test_split_deterministic_stratified (test_prereg.TestPrereg.test_split_deterministic_stratified) ... ok
test_tamper_refused (test_prereg.TestPrereg.test_tamper_refused) ... ok
test_bh_hand_example (test_stats.TestStats.test_bh_hand_example) ... ok
test_bootstrap_reproducible_seed (test_stats.TestStats.test_bootstrap_reproducible_seed) ... ok
test_fisher_known (test_stats.TestStats.test_fisher_known) ... ok
test_gate_null_fails (test_stats.TestStats.test_gate_null_fails) ... ok
test_gate_planted_signal_passes (test_stats.TestStats.test_gate_planted_signal_passes) ... ok
test_odds_ratio_and_cohens_h (test_stats.TestStats.test_odds_ratio_and_cohens_h) ... ok
test_wilson_known (test_stats.TestStats.test_wilson_known) ... ok

----------------------------------------------------------------------
Ran 21 tests in 0.274s

OK
```
