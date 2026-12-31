"""Summarize only explicitly selected daily JSON files from kas-cor/healthconnect-export."""
import argparse
import datetime as dt
import json
from pathlib import Path
from statistics import mean


def summarize(paths):
    records = {}
    for path in paths:
        if path.suffix.lower() != '.json' or path.stat().st_size > 64 * 1024**2:
            raise ValueError('请选择本地导出的逐日 JSON 文件')
        row = json.loads(path.read_text(encoding='utf-8-sig'))
        if not isinstance(row, dict) or not {'metadata', 'date'} <= row.keys():
            raise ValueError('仅支持 Health Connect Export 逐日格式，请先核对来源')
        date = dt.date.fromisoformat(row['date']).isoformat()
        zone = row['metadata']['timezone']
        if not isinstance(zone, str) or not zone or len(zone) > 100:
            raise ValueError('缺少原始时区')
        result = {'timezone': zone}
        for key, value in [('steps', 'total_steps'), ('sleep', 'total_duration_minutes')]:
            if row.get(key) is None or row[key].get('records_count') == 0:
                result[value] = None
                continue
            num = row[key][value]
            if type(num) is not int or num < 0:
                raise ValueError('数据单位不匹配')
            result[value] = num
        if date in records and records[date] != result:
            raise ValueError('同一日有不同版本，需在原生 App 核实后选择一份')
        records[date] = result
    if len({r['timezone'] for r in records.values()}) != 1:
        raise ValueError('检测到不同时区，请按原始时区分别查看')
    result = {'days': dict(sorted(records.items()))}
    for key in ['total_steps', 'total_duration_minutes']:
        observed = [row[key] for row in records.values() if row[key] is not None]
        result[key] = {'observed_days': len(observed), 'missing_days': len(records)-len(observed),
                       'mean': round(mean(observed), 1) if observed else None}
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('selected', type=Path, nargs='+')
    args = parser.parse_args()
    print(json.dumps(summarize(args.selected), indent=2, ensure_ascii=False))
