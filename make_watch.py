"""지켜보는 상품 DB를 watch.json으로 옮긴다.

사용법: python3 -I make_watch.py <watch 파일> <prices 파일> <jobs 파일>
각 파일은 한 줄에 문서 하나(id, data)인 DB 목록이다.
"""
import json
import sys


def docs(path):
    out = {}
    for line in open(path, encoding='utf8'):
        i = line.find('{')
        try:
            doc = json.loads(line[i:]) if i >= 0 else {}
        except ValueError:
            continue
        if isinstance(doc.get('data'), dict):
            out[doc['id']] = doc['data']
    return out


watch, prices, jobs = map(docs, sys.argv[1:4])
if 'auto' not in jobs or (watch and not set(watch) & set(prices)):
    sys.exit('DB 목록이 비었거나 형식이 달라 watch.json을 바꾸지 않았습니다.')
items = sorted(({'id': k, **v} for k, v in watch.items()), key=lambda x: str(x.get('added', '')))
data = {'watch': items, 'prices': {k: prices[k] for k in watch if k in prices}, 'job': jobs['auto']}
with open('watch.json', 'w', encoding='utf8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print(f"상품 {len(items)}개, 갱신 {jobs['auto'].get('at')}")
