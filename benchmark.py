"""In 6 bảng kiểm chứng abstract arXiv:2612.45710."""
from fractions import Fraction

import aihumanbalance_lab as lab


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Bằng chứng tổng hợp ==")
print(f"records {lab.RECORDS}, quantitative {lab.QUANT_OBS} = {pct(lab.quant_share())}")
print(f"không định lượng {lab.RECORDS - lab.QUANT_OBS} = {pct(lab.nonquant_share())}")
print(f"obs/record = {float(lab.obs_per_record()):.4f} (< 1)")

print("\n== 2. Mô phỏng ==")
print(f"Monte Carlo {lab.MC_TRIALS:,}, comparative {lab.COMPARATIVE:,} "
      f"= {lab.comparative_per_trial()}x")
print(f"{lab.CONFIGS} cấu hình x {lab.DOMAINS} miền = {lab.cells()} ô; "
      f"chia đều {lab.trials_per_cell()} trial/ô, "
      f"{lab.comparative_per_cell()} comparative/ô")
print(f"cặp cấu hình C(4,2) = {lab.config_pairs()}")

print("\n== 3. Headline 84.5% ==")
print(f"fail {pct(lab.FAIL_RATE)}, pass {pct(lab.pass_rate())}, "
      f"tỉ lệ fail/pass = {float(lab.fail_pass_ratio()):.4f}x")
for n in (48_000, 24_000, 10_000, 1_000):
    print(f"  nếu mẫu số {n:,}: fail = {lab.fail_count_if_denominator(n)}, "
          f"SE ~ {lab.se_points(n):.3f} điểm")

print("\n== 4. Chất lượng +11 vs ghi nhớ -12 ==")
print(f"tỉ lệ mất/gain = {float(lab.retention_quality_ratio()):.4f}x")
print(f"hòa vốn trọng số retention w = {float(lab.breakeven_retention_weight()):.4f}")
for w in (Fraction(0), Fraction(1, 2), Fraction(11, 12), Fraction(1), Fraction(2)):
    print(f"  w = {float(w):.4f}: net = {float(lab.net_score(w)):+.2f} điểm")

print("\n== 5. Đồ chơi veto không bù trừ (5 tiêu chí độc lập) ==")
for p in (0.6, 0.7, 0.8, 0.9, 0.95):
    print(f"  p mỗi tiêu chí {p}: pass cả 5 = {lab.veto_pass_probability(p) * 100:.2f}%")
print(f"  pass 15.50% suy ra p ~ {lab.implied_p_each():.4f}/tiêu chí")

print("\n== 6. Đồ chơi: thắng chất lượng vẫn trượt veto ==")
scores = [
    {"quality": 90, "criteria": [True, True, True, True, False]},
    {"quality": 80, "criteria": [True] * 5},
    {"quality": 70, "criteria": [True, False, True, True, True]},
]
best, veto_ok = lab.quality_only_ranking(scores)
print(f"  thắng chất lượng: cấu hình {best} (90 điểm, trượt 1 tiêu chí)")
print(f"  đạt veto: cấu hình {veto_ok}")
