# -*- coding: utf-8 -*-
r"""任務內容視窗改版回歸測試（2026/12/18）：用實際出貨的 index.html，Firebase 換本機假模組（完全不連真實 Firebase），隱藏 Edge 操作。
檢查：
  1. 1920x1080、1366x768 兩種解析度：視窗接近全螢幕、兩欄、匯報對象內容全文不用在小框裡捲、右欄各區看得到、底部計時列固定在畫面內
  2. 原有按鈕都在且點了有反應：改狀態、加／勾子任務、連結任務、補登、開始／暫停計時、刪除（確認視窗在最上層）、複製、寄信標記、Jira、歸檔、貼圖放大、Esc／X／點外圍關閉
  3. 沒有任何連到 Firebase／Google 的網路請求
截圖存到 _工具腳本\_截圖\20261218_任務視窗\
用法：python test_任務內容視窗.py
"""
import os, sys, json, tempfile, urllib.parse
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'index.html')
SHOT = os.path.join(HERE, '_截圖', '20261218_任務視窗')
os.makedirs(SHOT, exist_ok=True)
TMP = os.path.join(tempfile.gettempdir(), 'task_detail_test')
os.makedirs(TMP, exist_ok=True)
src = open(SRC, encoding='utf-8').read()

def mod(js):
    return 'data:text/javascript;charset=utf-8,' + urllib.parse.quote(js)

APP = mod("export const initializeApp=()=>({});")
AUTH = mod("""export const getAuth=()=>({currentUser:{uid:'u1',email:'t@test'}});
export const onAuthStateChanged=(a,cb)=>{setTimeout(()=>cb({uid:'u1',email:'t@test'}),0);return()=>{}};
export const signInWithEmailAndPassword=async()=>({});export const createUserWithEmailAndPassword=async()=>({});
export const signOut=async()=>{};export const sendPasswordResetEmail=async()=>{};
export const setPersistence=async()=>{};export const deleteUser=async()=>{};export const browserLocalPersistence={};""")
FS = mod("""export const getFirestore=()=>({});
export const doc=(db,...p)=>({path:p.join('/')});
const snap=(d)=>({exists:()=>!!d,data:()=>d,metadata:{hasPendingWrites:false}});
export const onSnapshot=(ref,cb)=>{ if(ref.path.endsWith('state/main')) setTimeout(()=>cb(snap(window.__DATA)),50); else setTimeout(()=>cb(snap(null)),50); return()=>{} };
export const setDoc=async(ref,d)=>{ if(ref.path.endsWith('state/main')) window.__saved=d; };
export const getDoc=async(ref)=>snap(ref.path.endsWith('state/main')?window.__DATA:(ref.path==='users/u1'?{createdAt:1}:null));
export const deleteDoc=async()=>{};""")

URLS = ['https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js',
        'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js',
        'https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js']
for u in URLS:
    assert src.count(json.dumps(u)) == 1, '找不到 Firebase 模組網址，假模組沒換到：' + u
page_src = src
for u, m in zip(URLS, [APP, AUTH, FS]):
    page_src = page_src.replace(json.dumps(u), json.dumps(m))

IMG = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
LONG = '\n'.join([
    '【匯報 Jeff】2027 年度人力預算初稿說明',
    '1. 各處提報職缺合計 42 個，其中 18 個是補離職缺、24 個是新增。',
    '2. 新增職缺集中在真空製造處（9）與客服（7），需要再跟處長確認排序。',
    '3. 預算差異：520 vs 528 的 8 人差在派遣轉正與 HTUS 兩名外派。',
    '4. 595 vs 591 的差異是熊本 HTJ 4 名當地編制是否併入集團表。',
    '5. 下週一前要回覆會計估列數，週三主管會議報告。',
    '6. 待確認：工讀生是否計入人數、留停復職的 3 位要不要先保留缺。',
    '7. 薪資調幅先用 3.5% 估，特殊加給另列一行。',
    '8. 年終月數依去年 2.2 個月估，員酬另計。',
    '9. 附件：人力預算 Excel（已全公式）、各處提報表彙整。',
    '10. 給 Jeff 的重點：總數、差異原因、要他決定的 2 件事。',
    '11. 補充：海外子公司（HTUS、HTJ）的外派津貼另外估列。',
    '12. 補充：明年 1 月起勞健保費率調整的影響另算。',
    '13. 最後一行：這段文字很長，改版前只看得到前兩行。',
])
now = 1797000000000
DATA = {
    'projects': [{'id': 'p1', 'name': '人力預算', 'color': '#a855f7'}, {'id': 'p2', 'name': '薪資', 'color': '#ec4899'}],
    'users': ['Jeff', '雅芳'], 'knowledge': [], 'deletedNotes': [], 'notes': [],
    'tasks': [
        {'id': 't1', 'text': '2027 人力預算初稿（給 Jeff）', 'note': LONG, 'status': 'todo', 'category': '人力預算',
         'assignee': 'Jeff', 'period': '上午', 'deadline': '2026-12-10', 'timeSpent': 135, 'createdAt': 1,
         'images': [IMG], 'linkedIds': ['t2'],
         'subtasks': [{'id': 's1', 'text': '彙整各處提報', 'done': True}, {'id': 's2', 'text': '差異分析 520 vs 528', 'done': False},
                      {'id': 's3', 'text': '寄 Jeff 確認', 'done': False}],
         'logs': [{'id': 'l1', 'start': '2026-12-15T09:00:00', 'end': '2026-12-15T10:00:00', 'duration': 60, 'note': '整理提報表'},
                  {'id': 'l2', 'start': '2026-12-16T14:00:00', 'end': '2026-12-16T14:45:00', 'duration': 45, 'manual': True, 'note': '差異分析'},
                  {'id': 'l3', 'start': '2026-12-17T10:00:00', 'end': '2026-12-17T10:30:00', 'duration': 30}]},
        {'id': 't2', 'text': '熊本 HTJ 預算', 'note': '短備註', 'status': 'in-progress', 'category': '薪資', 'createdAt': 2, 'linkedIds': ['t1']},
    ],
}
page_src = page_src.replace('<body>', '<body><script>window.__DATA=' + json.dumps(DATA, ensure_ascii=False) + ';</script>', 1)
page = os.path.join(TMP, 'detail.html')
open(page, 'w', encoding='utf-8').write(page_src)

fail = 0
def ok(label, cond):
    global fail
    fail += 0 if cond else 1
    print(('  [OK]   ' if cond else '  [錯誤] ') + label)

def saved_task(pg, tid='t1'):
    return pg.evaluate("(id) => { const s = window.__saved; return s ? (s.tasks || []).find(t => t.id === id) : null; }", tid)

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge', headless=True)
    ctx = br.new_context(viewport={'width': 1920, 'height': 1080}, accept_downloads=True)
    pg = ctx.new_page()
    errs, net = [], []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('dialog', lambda d: d.dismiss())   # window.confirm（連動相關任務）一律按取消
    pg.on('request', lambda r: net.append(r.url) if any(k in r.url for k in ('googleapis.com', 'firebaseio', 'gstatic.com/firebasejs', 'identitytoolkit')) else None)
    pg.goto('file:///' + page.replace('\\', '/'))
    pg.wait_for_selector('button[title^="放大成整頁"]', timeout=60000)
    pg.wait_for_timeout(1500)
    for _ in range(3):  # 關掉開頁的歡迎卡／提示
        m = pg.locator('div.fixed.inset-0:has(button):visible')
        if not m.count(): break
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        if m.count():
            b = m.first.locator('button'); b.nth(b.count() - 1).click(); pg.wait_for_timeout(300)

    board_cards_before = pg.locator('button[title^="放大成整頁"]').count()
    panel = pg.locator('[data-task-detail="panel"]')

    def open_detail():
        pg.locator('button[title^="放大成整頁"]').first.click(); pg.wait_for_timeout(600)

    def top_is(sel_js):
        return pg.evaluate("(f) => { const e = document.elementFromPoint(innerWidth/2, innerHeight/2); return !!(e && e.closest(f)); }", sel_js)

    def layout_check(w, h, tag):
        print(f'\n== {w}x{h} ==')
        pg.set_viewport_size({'width': w, 'height': h}); pg.wait_for_timeout(500)
        open_detail()
        ok('視窗有開', panel.count() == 1)
        bb = panel.bounding_box()
        ok(f'視窗接近全螢幕（{bb["width"]:.0f}x{bb["height"]:.0f}，畫面 {w}x{h}）', bb['width'] >= min(1400, w * 0.94) - 2 and bb['height'] >= h * 0.92 - 2)
        L = pg.locator('[data-task-detail="left"]').bounding_box(); R = pg.locator('[data-task-detail="right"]').bounding_box()
        ok(f'兩欄並排（左欄寬 {L["width"]:.0f}、右欄寬 {R["width"]:.0f}）', R['x'] >= L['x'] + L['width'] - 2 and abs(R['y'] - L['y']) < 4)
        note = pg.evaluate("() => { const t = document.querySelector('[data-task-detail=note]'); return {sh: t.scrollHeight, ch: t.clientHeight, fs: getComputedStyle(t).fontSize}; }")
        ok(f'匯報對象內容全文展開，不用在小框裡捲（scrollHeight {note["sh"]} / 實際高 {note["ch"]}）', note['sh'] <= note['ch'] + 2)
        ok(f'內文字級 ≥15px（{note["fs"]}）', float(note['fs'].replace('px', '')) >= 15)
        F = pg.locator('[data-task-detail="footer"]').bounding_box()
        ok(f'計時列固定在畫面內（底 {F["y"] + F["height"]:.0f} ≤ {h}）', F['y'] + F['height'] <= h + 1 and pg.locator('[data-task-detail="timer"]').is_visible())
        ok('狀態彩色標籤＋子任務進度條＋投入總計都在', pg.locator('[data-task-detail="status-select"]').is_visible()
           and pg.locator('[data-task-detail="sub-bar"]').count() == 1 and '2 小時 15 分' in pg.locator('[data-task-detail="total"]').inner_text())
        pg.screenshot(path=os.path.join(SHOT, f'{tag}_1_開啟.png'))
        # 右欄捲到底：投入歷程每一筆都看得到
        pg.locator('[data-task-detail="right"]').evaluate('e => e.scrollTop = e.scrollHeight'); pg.wait_for_timeout(300)
        logs_vis = pg.locator('[data-task-detail="logs"] > div').last.is_visible()
        ok('右欄可自己捲到底、最後一筆投入紀錄看得到', logs_vis)
        ok('右欄捲動時計時列仍在原位', abs(pg.locator('[data-task-detail="footer"]').bounding_box()['y'] - F['y']) < 1)
        pg.screenshot(path=os.path.join(SHOT, f'{tag}_2_右欄捲到底.png'))
        pg.locator('[data-task-detail="right"]').evaluate('e => e.scrollTop = 0')
        pg.locator('[data-task-detail="left"]').evaluate('e => e.scrollTop = e.scrollHeight'); pg.wait_for_timeout(200)
        pg.screenshot(path=os.path.join(SHOT, f'{tag}_3_左欄內容到底.png'))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        ok('Esc 關閉', panel.count() == 0)

    layout_check(1920, 1080, '1920x1080')
    layout_check(1366, 768, '1366x768')

    # 窄螢幕（手機／平板寬）自動變單欄
    print('\n== 800x900（窄螢幕）==')
    pg.set_viewport_size({'width': 1366, 'height': 768}); pg.wait_for_timeout(300)
    open_detail()   # 先在桌機寬開，再縮成窄螢幕（窄螢幕時網站本身的側欄遮罩會擋住看板，屬原有行為）
    pg.set_viewport_size({'width': 800, 'height': 900}); pg.wait_for_timeout(500)
    L = pg.locator('[data-task-detail="left"]').bounding_box(); R = pg.locator('[data-task-detail="right"]').bounding_box()
    ok('窄螢幕變單欄（右欄在左欄下方）', R['y'] >= L['y'] + L['height'] - 2)
    ok('窄螢幕計時列仍在畫面內', pg.locator('[data-task-detail="footer"]').bounding_box()['y'] + 10 < 900)
    pg.screenshot(path=os.path.join(SHOT, '800x900_單欄.png'))
    pg.locator('button[title^="關閉"]').first.click(); pg.wait_for_timeout(300)
    ok('X 關閉', panel.count() == 0)

    # 按鈕功能
    print('\n== 按鈕功能（1366x768）==')
    pg.set_viewport_size({'width': 1366, 'height': 768}); pg.wait_for_timeout(300)
    open_detail()
    pg.mouse.click(8, 400); pg.wait_for_timeout(300)
    ok('點外圍關閉', panel.count() == 0)
    open_detail()

    pg.locator('[data-task-detail="status-select"]').select_option('in-progress'); pg.wait_for_timeout(1200)
    st = saved_task(pg)
    ok(f'改狀態 → 進行中（存檔 status={st and st.get("status")}）', st and st.get('status') == 'in-progress')
    ok('狀態標籤跟著變', '進行中' in pg.locator('[data-task-detail="status-pill"]').inner_text())

    sub_in = pg.locator('input[placeholder="新增子任務，按 Enter"]').last
    sub_in.fill('測試子任務'); sub_in.press('Enter'); pg.wait_for_timeout(300)
    ok('加子任務 → 1/4 完成', pg.locator('[data-task-detail="sub-count"]').inner_text().startswith('1/4'))
    panel.locator('button[title="標為完成"]').first.click(); pg.wait_for_timeout(300)
    ok('勾子任務 → 2/4 完成、進度條 50%', pg.locator('[data-task-detail="sub-count"]').inner_text().startswith('2/4')
       and pg.locator('[data-task-detail="sub-bar"]').evaluate('e => e.style.width') == '50%')

    panel.locator('input[placeholder="分鐘"]').fill('30')
    panel.locator('button:has-text("+ 補登")').click(); pg.wait_for_timeout(1200)
    ok('補登 30 分 → 總計 2 小時 45 分', '2 小時 45 分' in pg.locator('[data-task-detail="total"]').inner_text())

    pg.locator('[data-task-detail="timer"]').click(); pg.wait_for_timeout(400)
    ok('按「開始」→ 變「暫停」', '暫停' in pg.locator('[data-task-detail="timer"]').inner_text())
    pg.locator('[data-task-detail="timer"]').click(); pg.wait_for_timeout(400)
    ok('按「暫停」→ 回到「開始」', '開始' in pg.locator('[data-task-detail="timer"]').inner_text())

    panel.locator('button[title^="複製這張任務"]').click(); pg.wait_for_timeout(200)
    ok('複製 → 按鈕變綠勾', 'bg-emerald-500' in (panel.locator('button[title^="複製這張任務"]').get_attribute('class') or ''))
    panel.locator('button[title^="標記用桌面 Outlook"]').click(); pg.wait_for_timeout(1200)
    ok('寄信（Outlook 草稿）標記 → 存檔 mailOutlook=true', (saved_task(pg) or {}).get('mailOutlook') is True)
    panel.locator('button:has-text("同步到 Jira")').click(); pg.wait_for_timeout(1200)
    ok('同步 Jira 勾選 → 存檔 syncToJira=true', (saved_task(pg) or {}).get('syncToJira') is True)

    panel.locator('img[alt="貼圖"]').first.click(); pg.wait_for_timeout(300)
    ok('點貼圖 → 放大圖在最上層', pg.evaluate("() => { const e = document.elementFromPoint(innerWidth/2, innerHeight/2); return e && e.alt; }") == '放大檢視')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    ok('放大圖開著時按 Esc 不會把任務視窗關掉', panel.count() == 1)
    pg.locator('img[alt="放大檢視"]').locator('..').locator('button[title="關閉"]').click(); pg.wait_for_timeout(300)

    panel.locator('button:has-text("+ 連結任務")').click(); pg.wait_for_timeout(400)
    ok('連結任務 → 選擇視窗蓋在任務視窗上面', not top_is('[data-task-detail="panel"]'))
    pg.screenshot(path=os.path.join(SHOT, '1366x768_4_連結任務視窗.png'))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    ok('連結視窗開著時按 Esc 不會把任務視窗關掉', panel.count() == 1)
    pg.mouse.click(8, 400); pg.wait_for_timeout(300)   # 點外圍關掉連結視窗
    ok('關掉連結視窗後任務視窗還在', panel.count() == 1)

    panel.locator('button[title^="歸檔到知識庫"]').click(); pg.wait_for_timeout(400)
    ok('歸檔 → 歸檔視窗蓋在任務視窗上面', pg.locator('text=歸檔到知識庫').last.is_visible() and not top_is('[data-task-detail="panel"]'))
    pg.mouse.click(8, 400); pg.wait_for_timeout(300)

    panel.locator('button[title="刪除任務"]').click(); pg.wait_for_timeout(400)
    ok('刪除 → 確認視窗出現且在最上層', pg.locator('text=確定要永久刪除此任務嗎').is_visible() and not top_is('[data-task-detail="panel"]'))
    pg.screenshot(path=os.path.join(SHOT, '1366x768_5_刪除確認.png'))
    pg.locator('button:has-text("取消")').last.click(); pg.wait_for_timeout(300)
    ok('按取消 → 任務還在', panel.count() == 1)

    t = pg.locator('[data-task-detail="left"] textarea').first
    t.fill('2027 人力預算初稿（給 Jeff）改標題'); pg.wait_for_timeout(1200)
    ok('改標題 → 存檔', (saved_task(pg) or {}).get('text', '').endswith('改標題'))
    pg.locator('[data-task-detail="deadline"]').fill('2027-01-05'); pg.wait_for_timeout(1200)
    ok('改截止日 → 存檔', (saved_task(pg) or {}).get('deadline') == '2027-01-05')
    panel.locator('select').filter(has_text='晚上/下班').select_option('下午'); pg.wait_for_timeout(1200)
    ok('改時段 → 存檔', (saved_task(pg) or {}).get('period') == '下午')
    panel.locator('select').filter(has_text='所有主管').select_option('雅芳'); pg.wait_for_timeout(1200)
    ok('改匯報對象 → 存檔', (saved_task(pg) or {}).get('assignee') == '雅芳')
    # 超長無空白子任務不可撐出橫向捲軸（審查發現，已補 min-w-0）
    sub_in.fill('https://example.com/' + 'A' * 150); sub_in.press('Enter'); pg.wait_for_timeout(300)
    ovf = pg.evaluate("() => ['left','right','body'].map(k => { const e = document.querySelector('[data-task-detail=' + k + ']'); return e.scrollWidth - e.clientWidth; })")
    ok(f'超長無空白子任務不撐出橫向捲軸（溢出 {ovf}）', max(ovf) <= 1)
    # 長內容在底部打字，左欄不可往上跳
    note_el = pg.locator('[data-task-detail="note"]')
    note_el.fill(LONG + '\n' + '\n'.join(f'第 {i} 行補充說明' for i in range(60))); pg.wait_for_timeout(500)
    pg.locator('[data-task-detail="left"]').evaluate('e => e.scrollTop = e.scrollHeight'); pg.wait_for_timeout(200)
    note_el.evaluate('t => { t.focus({preventScroll:true}); t.setSelectionRange(t.value.length, t.value.length); }')
    top0 = pg.locator('[data-task-detail="left"]').evaluate('e => e.scrollTop')
    pg.keyboard.type('ok'); pg.wait_for_timeout(300)
    top1 = pg.locator('[data-task-detail="left"]').evaluate('e => e.scrollTop')
    ok(f'長內容底部打字，左欄不往上跳（{top0} → {top1}）', top1 >= top0 - 2)
    pg.screenshot(path=os.path.join(SHOT, '1366x768_6_操作後.png'))
    # 已完成：頂部標籤與下拉同名、底部「已完成結案」可退回待辦
    pg.locator('[data-task-detail="status-select"]').select_option('done'); pg.wait_for_timeout(400)
    ok('改成已完成 → 頂部標籤寫「已完成」、底部顯示已完成結案',
       '已完成' in pg.locator('[data-task-detail="status-pill"]').inner_text() and pg.locator('[data-task-detail="footer"] >> text=已完成結案').count() == 1)
    pg.locator('[data-task-detail="footer"] >> text=已完成結案').click(); pg.wait_for_timeout(1200)
    ok('點已完成結案 → 退回待辦', (saved_task(pg) or {}).get('status') == 'todo')
    pg.locator('button[title^="關閉"]').first.click(); pg.wait_for_timeout(300)

    after_cards = pg.locator('button[title^="放大成整頁"]').count()
    ok(f'看板卡片數不變（{board_cards_before} → {after_cards}）', after_cards == board_cards_before)
    ok(f'頁面無 JS 錯誤 {errs[:1]}', not errs)
    ok(f'沒有任何 Firebase／Google 連線（{len(net)} 筆）', not net)
    br.close()
print('\n結果：', '全部 OK' if fail == 0 else f'{fail} 項錯誤', '｜截圖', SHOT)
sys.exit(1 if fail else 0)
