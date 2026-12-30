"""Kiểm chứng số học chính xác abstract arXiv:2612.45710 (AI-Human Balance).

Chỉ dùng số liệu trong abstract chính thức; mọi mô hình đồ chơi được
ghi rõ là minh họa, không phải số liệu gốc. Thư viện chuẩn thuần.
"""
from fractions import Fraction
import math

RECORDS = 237
QUANT_OBS = 207
MC_TRIALS = 24_000
COMPARATIVE = 48_000
CONFIGS = 4          # human-only, AI-only, conventional, guarded
DOMAINS = 2          # education, software engineering
FAIL_RATE = Fraction(845, 1000)   # 84.5% quality-favorable fail acceptability
QUALITY_GAIN = 11     # điểm, xấp xỉ
RETENTION_LOSS = 12   # điểm, xấp xỉ


def quant_share():
    return Fraction(QUANT_OBS, RECORDS)


def nonquant_share():
    return Fraction(RECORDS - QUANT_OBS, RECORDS)


def obs_per_record():
    return Fraction(QUANT_OBS, RECORDS)


def comparative_per_trial():
    return Fraction(COMPARATIVE, MC_TRIALS)


def cells():
    return CONFIGS * DOMAINS


def trials_per_cell():
    return Fraction(MC_TRIALS, cells())


def comparative_per_cell():
    return Fraction(COMPARATIVE, cells())


def config_pairs():
    return CONFIGS * (CONFIGS - 1) // 2


def pass_rate():
    return 1 - FAIL_RATE


def fail_pass_ratio():
    return FAIL_RATE / pass_rate()


def fail_count_if_denominator(n):
    """Số fail suy ra nếu mẫu số của 84.5% là n (abstract không in mẫu số)."""
    return FAIL_RATE * n


def se_points(n):
    """SE xấp xỉ chuẩn (điểm phần trăm) của tỉ lệ fail với mẫu số n."""
    p = float(FAIL_RATE)
    return math.sqrt(p * (1 - p) / n) * 100


def retention_quality_ratio():
    return Fraction(RETENTION_LOSS, QUALITY_GAIN)


def breakeven_retention_weight():
    """Trọng số w của retention để 11 - 12w = 0."""
    return Fraction(QUALITY_GAIN, RETENTION_LOSS)


def net_score(retention_weight):
    return QUALITY_GAIN - RETENTION_LOSS * retention_weight


def veto_pass_probability(p_each, criteria=5):
    """Đồ chơi: tiêu chí veto độc lập, mỗi tiêu chí đạt xác suất p."""
    return p_each ** criteria


def implied_p_each(pass_fraction=0.155, criteria=5):
    return pass_fraction ** (1 / criteria)


def quality_only_ranking(scores):
    """Đồ chơi: xếp hạng chỉ theo chất lượng vs veto không bù trừ.

    scores: list dict có 'quality' và 'criteria' (list bool đạt/không).
    Trả (thắng theo chất lượng, đạt veto) theo chỉ số.
    """
    best_quality = max(range(len(scores)), key=lambda i: scores[i]["quality"])
    veto_ok = [i for i, s in enumerate(scores) if all(s["criteria"])]
    return best_quality, veto_ok
