# -*- coding: utf-8 -*-
r"""便利貼圖片放大回歸測試（2026/12/09）：用實際出貨的 index.html，Firebase 換本機假模組，隱藏 Edge 操作：
  1. 便利貼卡片上點圖 → 放大圖在最上層（畫面中心點到的是放大圖）
  2. 便利貼「放大成整頁」後再點圖 → 放大圖要蓋在整頁便利貼上面（之前被壓在底下看不到）
  3. 點放大圖外圍關閉 → 回到整頁便利貼，不會一起關掉
用法：python test_便利貼放大看圖.py
"""
import os, sys, json, tempfile, urllib.parse
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'index.html')
OUT = os.path.join(tempfile.gettempdir(), 'note_lightbox_test')
os.makedirs(OUT, exist_ok=True)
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

page_src = (src.replace('"https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js"', json.dumps(APP))
               .replace('"https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js"', json.dumps(AUTH))
               .replace('"https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js"', json.dumps(FS)))
IMG = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAZAAAAEsCAIAAABi1XKVAAAENklEQVR4nO3OQQkAQRAEsfFves9C/4qDQATk3h3AL/QDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOAUT8AGPUDgFE/ABj1A4BRPwAY9QOA0Qdtswaeq7Rl+AAAAABJRU5ErkJggg=='
DATA = {
    'tasks': [], 'projects': [], 'users': ['Jeff', '雅芳'], 'knowledge': [], 'deletedNotes': [],
    'notes': [{'id': 'n1', 'text': 'Jeff：組織異動', 'createdAt': 1, 'images': [IMG]}],
    'noteSheets': [{'id': 'active', 'title': '目前', 'builtin': True}, {'id': 'jeff', 'title': 'Jeff'},
                   {'id': 'stashed', 'title': '暫存', 'builtin': True}],
}
page_src = page_src.replace('<body>', '<body><script>window.__DATA=' + json.dumps(DATA, ensure_ascii=False) + ';</script>', 1)
page = os.path.join(OUT, 'notes.html')
open(page, 'w', encoding='utf-8').write(page_src)

fail = 0
def ok(label, cond):
    global fail
    fail += 0 if cond else 1
    print(('  [OK]   ' if cond else '  [錯誤] ') + label)

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge', headless=True)
    pg = br.new_page(viewport={'width': 1600, 'height': 1000})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file:///' + page.replace('\\', '/'))
    pg.wait_for_selector('text=隨手筆記', timeout=60000)
    pg.wait_for_timeout(1500)
    modal = pg.locator('div.fixed.inset-0')
    if modal.count():
        print('  （開頁彈窗：', modal.first.inner_text()[:120].replace('\n', ' '), '→ 關閉）')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        if modal.count():
            btns = modal.first.locator('button')
            btns.nth(btns.count() - 1).click(); pg.wait_for_timeout(300)
    pg.locator('text=隨手筆記').first.click()
    pg.wait_for_selector('img[alt="貼圖"]', timeout=20000)
    top = lambda: pg.evaluate("() => { const e = document.elementFromPoint(innerWidth/2, innerHeight/2); return e ? (e.alt || e.className.slice(0,40)) : null; }")
    # 1. 卡片上點圖
    pg.locator('img[alt="貼圖"]').first.click(); pg.wait_for_timeout(400)
    ok(f'卡片點圖 → 最上層是放大圖（實際 {top()}）', top() == '放大檢視')
    pg.locator('button[title="關閉"]').last.click(); pg.wait_for_timeout(300)
    ok('關閉放大圖', pg.locator('img[alt="放大檢視"]').count() == 0)
    # 2. 放大成整頁 → 點圖
    pg.locator('button[title^="放大成整頁"]').first.click(); pg.wait_for_timeout(500)
    ok('整頁便利貼已開', pg.locator('text=隨手筆記（直接作業').count() == 1)
    pg.locator('img[alt="貼圖"]').last.click(); pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(OUT, 'detail_lightbox.png'))
    ok(f'整頁便利貼點圖 → 最上層是放大圖（實際 {top()}）', top() == '放大檢視')
    # 3. 點外圍關閉放大圖，整頁便利貼仍在
    pg.mouse.click(20, 500); pg.wait_for_timeout(400)
    ok('點外圍 → 放大圖關閉', pg.locator('img[alt="放大檢視"]').count() == 0)
    ok('整頁便利貼還開著', pg.locator('text=隨手筆記（直接作業').count() == 1)
    ok(f'頁面無 JS 錯誤 {errs[:1]}', not errs)
    br.close()
print('結果：', '全部 OK' if fail == 0 else f'{fail} 項錯誤', '｜截圖', OUT)
sys.exit(1 if fail else 0)
