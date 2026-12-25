"""Same test in every browser engine and device. Usage: python browser_test.py NAME OUTDIR"""
import sys, json, pathlib
from playwright.sync_api import sync_playwright
name, out = sys.argv[1], pathlib.Path(sys.argv[2])
URL = (pathlib.Path(__file__).parent / 'index.html').resolve().as_uri()
CASES = {  # name: engine, channel, device or size
 'chrome': ('chromium', 'chrome', (1280, 900)), 'edge': ('chromium', 'msedge', (1280, 900)),
 'firefox': ('firefox', None, (1280, 900)), 'safari_mac': ('webkit', None, (1280, 900)),
 'iphone_se': ('webkit', None, 'iPhone SE'), 'iphone_14': ('webkit', None, 'iPhone 14'), 'iphone_14_sideways': ('webkit', None, 'iPhone 14 landscape'),
 'ipad': ('webkit', None, 'iPad (gen 7)'), 'pixel_7': ('chromium', None, 'Pixel 7'), 'galaxy_s9': ('chromium', None, 'Galaxy S9+'),
 'firefox_narrow': ('firefox', None, (320, 640)),
}
eng, channel, dev = CASES[name]
bad = []
def check(label, ok, info=''):
    if not ok: bad.append(f'{label} {info}')
with sync_playwright() as p:
    b = getattr(p, eng).launch(**({'channel': channel} if channel else {}))
    opts = dict(p.devices[dev]) if isinstance(dev, str) else {'viewport': {'width': dev[0], 'height': dev[1]}}
    opts.pop('default_browser_type', None)
    c = b.new_context(**opts, offline=True); pg = c.new_page(); touch = opts.get('has_touch', False)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
    pg.goto(URL); pg.wait_for_selector('#list li')
    act = (lambda l: l.tap()) if touch else (lambda l: l.click())
    vp0 = pg.evaluate('innerWidth')
    over = lambda: pg.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
    check('sideways scroll at start', over() <= 0, over())
    pg.screenshot(path=out / f'{name}_1.png')
    # tap or click every part on both figures at a real point
    done = set(); n = 0
    for part_of_figure in ('start', 'center', 'end'):  # a phone held sideways can't show the whole figure at once
        pg.evaluate(f"document.getElementById('figs').scrollIntoView({{block:'{part_of_figure}'}})")
        pts = pg.evaluate('''()=>{const r=[];document.querySelectorAll('.figs svg').forEach((sv,i)=>{const b=sv.getBoundingClientRect(),m={};
          for(let y=b.top+1;y<b.bottom;y+=3)for(let x=b.left+1;x<b.right;x+=3){const g=document.elementFromPoint(x,y)?.closest('svg [data-part]');(m[g?g.dataset.part:'none']??=[]).push([x,y])}
          for(const k in m){if(k==='none')continue;const a=m[k];let best=a[0],bd=-1;for(const p of a){const d=Math.min(...Object.entries(m).filter(([j])=>j!==k).flatMap(([,q])=>q).map(q=>Math.hypot(p[0]-q[0],p[1]-q[1])));if(d>bd){bd=d;best=p}}r.push([i,k,best])}});return r}''')
        for i, k, (x, y) in pts:
            if (i, k) in done or not 4 < y < pg.viewport_size['height'] - 75: continue  # a phone shows the next-step bar at the bottom
            done.add((i, k)); press = pg.touchscreen.tap if touch else pg.mouse.click
            press(x, y); got = pg.evaluate('[part, document.querySelector(`button[data-part="${part}"]`)?.getAttribute("aria-pressed")]')
            check(f'figure {i} {k}', got == [k, 'true'], got); n += got == [k, 'true']
            if got[0] == k: press(x, y)
    check('parts found', len(done) == 26, len(done))
    pg.fill('#q', 'ALS'); pg.wait_for_timeout(500); a = pg.locator('#live').inner_text(); pg.fill('#q', 'long-covid'); pg.wait_for_timeout(500); check('search', int(a.split()[0]) < 60 and not pg.locator('#live').inner_text().startswith('0'), a); pg.fill('#q', ''); pg.wait_for_timeout(500)
    # every button, pressed the way a person would; on phones the next-step bar must appear and work
    for k in pg.evaluate("[...document.querySelectorAll('button[data-part]')].map(e=>e.dataset.part)"):
        act(pg.locator(f'button[data-part={k}]')); check(f'button {k}', pg.evaluate('part') == k, pg.evaluate('part'))
    if vp0 <= 980:
        check('bar shows', pg.locator('#go').is_visible()); act(pg.locator('#go a').last); pg.wait_for_timeout(200)
        check('bar goes to results', not pg.locator('#go').is_visible() and -2 <= pg.evaluate("document.getElementById('s3').getBoundingClientRect().top") < 200, pg.evaluate("[document.getElementById('go').hidden,document.getElementById('s3').getBoundingClientRect().top]"))
    # button, choices, groups
    act(pg.locator('button[data-part=back]')); act(pg.locator('[data-need=home]')); act(pg.locator('[data-bar=func]'))
    live = pg.locator('#live').inner_text()
    v = [int(x) for x in __import__('re').findall(r'\d+', live)]; check('counts', len(v) == 4 and v[0] == sum(v[1:]) == int(pg.locator('button[data-part=back] span').nth(1).inner_text()) and min(v) > 0, live)
    act(pg.locator('[data-tab=no]')); check('May not work', pg.locator('#list li').count() == min(10, int(pg.locator('#nno').inner_text())), pg.locator('#list li').count())
    act(pg.locator('[data-tab=ask]')); act(pg.locator('#more')); check('show more', pg.locator('#list li').count() == 20)
    check('proof on cards', pg.locator('#list .quote').count() > 0 or pg.locator('#list .why').count() > 0)
    act(pg.locator('[data-ask=pay]')); check('travel rules', 'you must be able to travel' in pg.locator('#d, #list').all_inner_texts().__str__() or int(pg.locator('#nno').inner_text()) >= v[3], live); check('keeps my tab', pg.evaluate('tab') == 'ask'); act(pg.locator('[data-ask=pay]'))
    # details window
    act(pg.locator('#list button').first); check('details opens', pg.locator('#d').is_visible())
    bx = pg.locator('#d').bounding_box(); vp = pg.viewport_size
    check('details fits screen', bx['x'] >= 0 and bx['x'] + bx['width'] <= vp['width'] + 1 and bx['height'] <= vp['height'], bx)
    pg.screenshot(path=out / f'{name}_2.png')
    pg.locator('#d .row >> text=Close').scroll_into_view_if_needed(); act(pg.locator('#d .row >> text=Close')); check('details closes', not pg.locator('#d').is_visible())
    pg.locator('#list button').first.focus(); pg.keyboard.press('Enter'); check('opens by keyboard', pg.locator('#d').is_visible())
    pg.keyboard.press('Escape'); check('Escape closes', not pg.locator('#d').is_visible())
    check('focus returns', pg.evaluate('document.activeElement===document.querySelector("#list button")'))
    # age, search, reset
    pg.fill('#age', '10'); pg.fill('#q', 'migraine'); pg.wait_for_timeout(500); check('age and search', 'rule to check' in pg.locator('#live').inner_text() or '0 opp' in pg.locator('#live').inner_text())
    act(pg.locator('button[type=reset]')); pg.wait_for_function('$("live").textContent==="2,504 opportunities."', timeout=5000)
    check('sideways scroll after use', over() <= 0, over())
    small = pg.evaluate('''[...document.querySelectorAll('button,input,a')].filter(e=>e.offsetParent&&!e.closest('footer')&&!e.matches('.skip')).map(e=>[e.textContent.trim().slice(0,25)||e.id||e.type,(e.closest('label.ck')||e).getBoundingClientRect()]).filter(([,r])=>r.height<24||r.width<24).map(([t,r])=>t+' '+Math.round(r.width)+'x'+Math.round(r.height))''')
    check('targets under 24 px', not small, small[:5])
    pg.locator('#s4').scroll_into_view_if_needed(); pg.evaluate("document.getElementById('s4').scrollIntoView()"); pg.screenshot(path=out / f'{name}_3.png')
    pg.evaluate("document.querySelector('.scroll').scrollLeft=260"); pg.screenshot(path=out / f'{name}_4.png')
    check('page errors', not errs, errs[:3])
    print(f'{name:20} {b.version:16} figure taps {n}/26  ' + ('ALL PASS' if not bad else 'PROBLEMS: ' + ' | '.join(bad)))
    b.close()
