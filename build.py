#!/usr/bin/env python3
"""Build index.html and luxury_design_hotels.csv from src/hotels.psv + src/template.html."""
import csv, json, pathlib
root = pathlib.Path(__file__).parent
keys = ['zh','en','group','brand','designer','address','city','country','region','season','highlight','lat','lng']
hotels = []
for line in (root/'src/hotels.psv').read_text(encoding='utf-8').splitlines():
    if not line.strip() or line.startswith('#'): continue
    parts = line.split('|')
    assert len(parts) == len(keys), line
    h = dict(zip(keys, parts)); h['lat'] = float(h['lat']); h['lng'] = float(h['lng'])
    assert -90 <= h['lat'] <= 90 and -180 <= h['lng'] <= 180, line
    hotels.append(h)
assert len({h['en'] for h in hotels}) == len(hotels), 'duplicate names'
html = (root/'src/template.html').read_text(encoding='utf-8')
html = html.replace('/*__DATA__*/[]', json.dumps(hotels, ensure_ascii=False, separators=(',',':'))).replace('__COUNT__', str(len(hotels)))
(root/'index.html').write_text(html, encoding='utf-8')
cols = ['中文名称','英文名称','所属集团','品牌','主创建筑/室内设计师','地址','城市','国家','区域','最佳入住季节','设计美学亮点','纬度','经度']
with open(root/'luxury_design_hotels.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(cols)
    for h in hotels: w.writerow([h[k] for k in keys])
print(len(hotels), 'hotels ->', 'index.html, luxury_design_hotels.csv')
