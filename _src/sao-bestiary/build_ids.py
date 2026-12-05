"""配裝短代碼的裝備編號表。
build.py 產生 index.html 之後執行：找出網頁上所有能裝備的東西，
還沒有編號的就「加在清單最後面」，然後重新 build。
已經有的編號永遠不改、不刪（改名的舊名稱也留著），所以舊代碼永遠有效。
編號＝名稱在 names 裡的位置 + 1，用 2 碼 36 進位表示（00 保留給空欄位），最多 1295 件。"""
import json, os, subprocess, sys
from playwright.sync_api import sync_playwright
F = 'build_ids.json'
data = json.load(open(F, encoding='utf-8')) if os.path.exists(F) else {
    'note': '配裝短代碼的裝備編號：第 n 個名稱的編號＝n 的 2 碼 36 進位（00＝空）。只能往後加，不能改順序、不能刪。',
    'names': []}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto('file://' + os.path.abspath('index.html') + '#build'); pg.wait_for_timeout(1500)
    items = pg.evaluate("""() => { const order = BSLOTS.map(([k]) => slotKind(k));
      return Object.values(invDB()).filter(x => slotOf(x)).map(x => [order.indexOf(slotOf(x)), x.lv || 0, x.n]); }""")
    b.close()
items.sort(key=lambda a: (a[0], a[1], a[2]))
have = set(data['names']); new = [n for _, _, n in items if n not in have]
data['names'] += new
if len(data['names']) > 1295: sys.exit('編號用完了（超過 1295 件），要改成 3 碼')
if new:
    json.dump(data, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    subprocess.run([sys.executable, 'build.py'], check=True)
print(f'裝備編號：共 {len(data["names"])} 件，這次新增 {len(new)} 件')
