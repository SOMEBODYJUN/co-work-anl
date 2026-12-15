"""Corrections used only in review copies. Keys reflect human-reviewed cases."""
import csv
from pathlib import Path
F = "ZH-F000228C4B"
B8 = "ZH-B8404EDAE7"
BB = 'M02-A-v0.1:07-'
REPEAT = {
    **{f"{F}:AP{i:03}":f"V5:A{i+28:03}" for i in (1,2,3,4,6)},
    'XH-7A96BDD136:AP001':'V8:E0036',
    'XH-A65F0F8AB9:AP002':'B:A029',
    f'{B8}:AP009':BB+'0011',
    f'{B8}:AP011':BB+'0013',
}
# Existing rank statements. Do not extend them beyond the original eligibility window.
EXACT = {
    '前五前六均为rank1（1%左右）':1,
    'rk:  1（大概1.5%）':1,
    '我投夏令营的时候成绩排名是第三':3,
    '专业总人数大约在 130 左右rkrk1':1,
    'rank3，前4%':3,
    '专业排名：rk1，前1.5%':1,
}
def ordinal(token, witness):
    return int(token.split('/')[0]) if '/' in token else EXACT.get(witness)
def passing(pct, number):
    if pct == 1 or (number is not None and number <=3): return 1
    if pct == 0 and number is not None and number > 3: return 0
    return None
