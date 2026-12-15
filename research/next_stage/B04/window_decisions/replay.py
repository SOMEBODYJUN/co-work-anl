"""Recheck local observations and bounded comparisons. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OLD = ROOT / 'research/B/20261213_quant_study/continuation/options_joint_next'
A = ROOT / 'research/A/v5_p2'
sys.path.insert(0, str(OLD))
import run as previous
from readlists import checksum, csvdata, inputs, write

BASE = '9ae357c845c2cc24ab9ab93e7d4b476b9e7ee854'
CASE = 'ZH-729109FDD8'
PACKET = A / 'packets' / (CASE + '.json')
APPLICATIONS = A / 'analysis/applications.csv'


def verify_sources(docs, ids):
    spans, evidence, frame, leads = [], {}, [], []
    for row in previous.read(HERE / 'anchors.psv'):
        s, k, q = row['source_id'], row['key'], row['quote']
        d = docs[s]
        assert k not in evidence and d['text'].count(q) == 1, k
        start = d['text'].index(q)
        evidence[k] = dict(source_id=s, field='text', quote=q, start=start, end=start + len(q))
        spans.append(dict(**row, start=start, end=start + len(q), family=ids[s]['family'], source_sha=d['sha']))
    assert all(docs[evidence[k]['source_id']]['year'] == 2026
               for k in ('click','N_summary','U26_result'))
    packet = json.loads(PACKET.read_text(encoding='utf8'))['records']
    index = {r['id'].split(':')[1]: r for r in packet}
    for rid, key in zip(['R0068','R0069','R0074','R0075','R0138'],
                        ['D_signal','D_file','T_signal','T_file','click'], strict=True):
        assert index[rid]['evidence'] == [evidence[key]]
    accepted = index['R0138']
    assert accepted['object'] is None and accepted['value']['school'] is None and accepted['value']['accepted']
    aps = {r['application_id']:r for r in csvdata(APPLICATIONS) if r['thread_id']==CASE}
    pair = [aps[CASE + ':AP0' + num] for num in ('12','13')]
    assert accepted['value']['candidates'] == [r['name'] for r in pair]
    assert all(r['choice']=='system_filled' and not r['acceptance_reported'] for r in pair)
    assert ids['ZH-6EE06AADEA']['family']==ids[CASE]['family']
    # Retrieval diagnostics only. One document can match multiple searches.
    patterns = dict(two_and_click=['大连理工|大工', '天津大学|天大', '点了接受|点击接受'],
                    day_and_hour=['9[.月/]?24|九月二十四', '14[时点:：]|下午[两二2]点'])
    threads = {r['source_id'] for r in spans}
    for s, d in sorted(docs.items()):
        if d['thread_id'] in threads:
            frame.append(dict(source_id=s, source_sha=d['sha'], kind=d['kind'], family=ids[s]['family'],
                              thread=d['thread_id'], chars=len(d['text']), title=d['title'] if d['kind']=='article' else ''))
        for name, keys in patterns.items():
            m = [re.search(p,d['text']) for p in keys]
            if all(m):
                leads.append(dict(search=name, source_id=s, thread=d['thread_id'], family=ids[s]['family'],
                                  anchored_thread=int(d['thread_id'] in threads),
                                  first_hits=' '.join(str(x.start()) for x in m)))
    assert CASE in {r['source_id'] for r in leads if r['search']=='two_and_click'}
    assert {'ZH-E4B19C4B89','XH-51A48867FF'} <= {r['source_id'] for r in leads if r['search']=='day_and_hour'}
    return dict(evidence=spans, inventory=frame, leads=leads)


def calendar():
    rules = previous.read(HERE/'rules.psv')
    p = {r['key']:dict(kv.split('=') for kv in r['parameters'].split()) for r in rules}
    assert len(p)==len(rules) and p['retest']['retest_required']=='1'
    assert p['parallel']['parallel']=='3' and p['one']['max_accept']=='1'
    assert p['tju']['deadline']==p['ruc']['deadline']=='unknown'
    filing, test, opening = [datetime.fromisoformat(p['clock'][k]) for k in ('file','retest','accept')]
    assert filing < test < opening
    # The injunction affects student-side acceptance. It says nothing about dispatch times.
    dut = p['dut']
    assert opening == datetime.fromisoformat(dut['split'])
    early_deadline = datetime.fromisoformat(dut['early_limit'])
    filing_deadline = filing + timedelta(hours=int(dut['file_hours']))
    schedule = []
    for case, start, stop, condition in [
        ('D_or_T_earliest', filing, opening, '按当日最早可报时刻算至全国可确认起点，间隔上界'),
        ('D_early_latest', filing_deadline, opening, '仅若大工方式一按时填报，间隔下界'),
        ('D_earlier_notice', opening, early_deadline, '仅早于系统开放发出，个人可操作长度至多如此'),
        ('NJU_phone', opening, datetime(2026,9,24,14,30), '本人南大来电距系统开放，不代表人大已经发出或尚未失效')]:
        schedule.append(dict(case=case, start=start, stop=stop, minutes=int((stop-start).total_seconds()//60),
                             condition=condition))
    assert [r['minutes'] for r in schedule] == [4620,4260,60,30]
    # Sensitivity, no deadline imputed to RUC and no time imputed to a system notification.
    gap = schedule[-1]['minutes']
    phone = [dict(phone_after_open=gap, assumed_lag=lag, buffer=buf,
                  min_deadline_offset_strict=gap+lag+buf+1, min_deadline_offset_equal_ok=gap+lag+buf)
             for lag,buf in product((0,5,15,30),(0,5,15))]
    assert p['pmo']['extra_interview']=='unknown' and p['pmo']['unit_required']=='1'
    camp_end = datetime.fromisoformat(p['camp']['end'])
    assert camp_end.day==21 and camp_end < datetime(2026,8,20) < opening
    # Hold the two reported July camp outcomes fixed. Separate September local and national steps.
    # '26' in the thread title does not prove a 2026 calendar year. Never assign this year from metadata.
    summer = [dict(assume_2026_PMO_camp_link=matched, NJU_signup=1, PMO_signup=a,
                   NJU_new_interview=1, PMO_new_interview=b, total_new_interviews=1+b,
                   summer_can_accept=0 if matched else '?')
              for matched,a,b in product((0,1),repeat=3)
              if not matched or a==int(p['pmo']['second_local_signup'])]
    return p, opening, dict(timeline=schedule, phone=phone, summer=summer)


def old_panel(opening):
    old = [r for r in csvdata(OLD/'results/actions.csv') if r['panel']=='main' and r['observed']=='continue']
    assert len(old)==10 and len({r['family'] for r in old})==6
    reference = [r for r in csvdata(OLD/'results/joint.csv')
                 if r['scope']=='main' and r['dropped']=='' and r['scenario']=='ignore_pledges']
    t = {r['key'] for r in old if r['pledge']=='U26'}
    z = {r['key'] for r in old if r['pledge']=='U25'}
    assert t=={'T2','T3'} and z=={'Z2','Z3','Z4'}
    gate = datetime(2026,9,20).date() < opening.date()
    assert gate
    updated = [dict(r,formal_pair='N') if r['key'] in t and gate else r for r in old]
    bounds, traces = [], []
    for mode in ('direct','context'):
        for r, v in zip(old,updated,strict=True):
            rows = [previous.worlds(a,mode) for a in (r,v)]
            encode = lambda options: ' '.join(''.join(map(str,w)) for w in options)
            traces.append(dict(key=r['key'], family=r['family'], mode=mode, before=encode(rows[0]),
                               at_comparison=encode(rows[1]), possible_if_no_U25_return=int(
                                   r['key'] not in z and (1,1,1) in rows[1])))
        for label, panel in [('previous',old),('fixed_20sep',updated)]:
            for b in previous.joint_bounds(panel,mode,'main'):
                if b['scenario'] != 'ignore_pledges':
                    continue
                if label=='previous':
                    assert {k:str(v) for k,v in b.items()} in reference
                # Separate, stricter endpoint: outside of the blocked U25 rows, retain
                # the possibility of willingness, never assume its presence for a lower bound.
                keys = [r['key'] for r in panel if (1,1,1) in previous.worlds(r,mode)]
                weight = dict(zip((r['key'] for r in panel), previous.weights(panel,b['weight']),strict=True))
                assert sum(weight[k] for k in keys)==b['formal_pair_hi']
                keep = [k for k in keys if k not in z]
                bounds.append(dict(mode=mode, weight=b['weight'], scenario=label, n=b['n'], families=b['families'],
                                   assignments=b['assignments'], formal_lo=b['formal_pair_lo'],
                                   formal_hi=b['formal_pair_hi'], H_minus_F_lo=b['overlap_without_formal_lo'],
                                   H_minus_F_hi=b['overlap_without_formal_hi'], possible=' '.join(keys),
                                   willing_if_no_U25_return_lo=0, willing_if_no_U25_return_hi=sum(weight[k] for k in keep),
                                   possible_if_no_U25_return=' '.join(keep)))
    assert [r['formal_hi'] for r in bounds if r['weight']=='action']==[6,4,4,4]
    assert all(r['willing_if_no_U25_return_hi']==(2 if r['weight']=='action' else Q(1,6))
               for r in bounds if r['scenario']=='fixed_20sep')
    return dict(panel=bounds, changes=traces)


def decisions(p):
    # D, T each have a cumulative pre-click retest status, current eligibility and current willingness.
    # O reduces all other routes to a flag. A click on O additionally requires one usable, wanted O.
    states = []
    for d,t,o in product(range(4),range(4),range(2)):
        at = lambda n: ''.join(k for k,v in [('D',d),('T',t)] if v>=n)
        retests = at(1)+('O' if o else '')
        can, willing = at(2), at(3)
        for clicked in willing+('O' if o else ''):
            other = willing.replace(clicked,'')
            states.append(dict(D=d,T=t, outside_retest=o, retests=retests, clicked=clicked,
                               can=can, willing=willing, other=other, can_n=len(can),
                               willing_n=len(willing), other_n=len(other), D_wanted=int(d==3), T_wanted=int(t==3),
                               after_success_additional=int(p['one']['further_after_success'])))
    # Cross-check against a full Boolean enumeration, projecting all outside routes to one.
    def decode(bits):
        return tuple(sum(bits[i:i+3]) for i in (0,3,6))
    witness = set()
    for bits in product((0,1),repeat=9):
        if all(bits[i]>=bits[i+1]>=bits[i+2] for i in (0,3,6)):
            d,t,o = decode(bits)
            for k,j in zip('DTO',(2,5,8),strict=True):
                if bits[j]:
                    witness.add((d,t,int(o>0),k))
    assert len(states)==len(witness)==32
    assert {(r['D'],r['T'],r['outside_retest'],r['clicked']) for r in states}==witness
    answers = []
    for question, get in [
            ('no_extra',lambda r:'?'), ('outside_retest',lambda r:r['outside_retest']),
            ('full_retests',lambda r:r['retests']), ('clicked',lambda r:r['clicked']),
            ('full_named_can',lambda r:r['can'] or '-'),
            ('full_named_willing',lambda r:r['willing'] or '-'),
            ('D_retest',lambda r:int(r['D']>0)), ('T_retest',lambda r:int(r['T']>0))]:
        groups = defaultdict(list)
        for r in states:
            groups[get(r)].append(r)
        for answer,g in sorted(groups.items()):
            keys = ('can_n','willing_n','other_n','D_wanted','T_wanted')
            row = dict(question=question, answer=answer,
                       click_set=''.join(sorted({r['clicked'] for r in g})),
                       named_sets=' '.join(sorted({r['willing'] or '-' for r in g})))
            for k in keys:
                row[k+'_lo'] = min(r[k] for r in g)
                row[k+'_hi'] = max(r[k] for r in g)
            answers.append(row)
    lookup = {(r['question'],r['answer']):r for r in answers}
    v = lookup['outside_retest',0]
    assert v['D_wanted_lo']+v['T_wanted_lo']==0 and v['willing_n_lo']==1 and v['other_n_hi']==1
    assert lookup['no_extra','?']['willing_n_lo']==0 and lookup['no_extra','?']['other_n_hi']==2
    assert all(lookup['full_retests',k]['click_set']==k and lookup['full_retests',k]['other_n_hi']==0
               for k in 'DTO')
    return dict(states=states, answers=answers)


def main(out):
    docs, ids, fp = inputs(ROOT)
    p, opening, clocks = calendar()
    tables = verify_sources(docs,ids) | clocks | old_panel(opening) | decisions(p)
    sources = [PACKET, APPLICATIONS, OLD/'results/actions.csv', OLD/'results/joint.csv',
               HERE/'anchors.psv', HERE/'rules.psv', HERE/'intervention.jsonl', Path(__file__).resolve()]
    modules = ('run','measure','frame','extend','retrieve','evaluate','estimate','compare','readlists')
    sources += [Path(sys.modules[k].__file__).resolve() for k in modules]
    sources.append(OLD.parents[1]/'joint_followup/options/extension/frame.py')
    for path in sources:
        fp[str(path.relative_to(ROOT))] = checksum(path)
    out.mkdir(parents=True, exist_ok=False)
    for name,rows in tables.items():
        write(out/(name+'.csv'),rows)
    meta = dict(base=BASE, sha256=fp, output_sha256={f.name:checksum(f) for f in out.glob('*.csv')},
                corpus=Counter(d['kind'] for d in docs.values()),
                hits=Counter(r['search'] for r in tables['leads']),
                inventory=Counter(r['kind'] for r in tables['inventory']),
                rows={k:len(v) for k,v in tables.items()})
    (out/'run.json').write_text(json.dumps(meta,indent=2,sort_keys=True)+'\n',encoding='utf8')
    print(meta['rows'],meta['hits'],meta['inventory'])


if __name__=='__main__':
    main(Path(sys.argv[1]))
