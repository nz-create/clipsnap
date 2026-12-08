#!/usr/bin/env python3
"""把 updates.json 的中文内容静态注入 intro.html 与 changelog.html。
用途：让无脚本环境和搜索引擎直接读到更新内容，JS 加载后再按语言重绘。
用法：python3 build-notes.py
"""
import json, re, pathlib

root = pathlib.Path(__file__).parent
data = json.loads((root / 'updates.json').read_text())
ui = {'new': '新功能', 'improve': '改进', 'fix': '修复'}
vers = data['versions']

def block(item, k='zh'):
    t = item[k]
    lis = ''.join('<li>%s</li>' % x for x in t['items'])
    return ('<article class="ver" id="%s"><div class="ver-head"><span class="ver-v">%s</span>'
            '<span class="tag %s">%s</span><time datetime="%s">%s</time></div>'
            '<h2>%s</h2><ul>%s</ul></article>' % (
                item['v'], item['v'], item['tag'], ui[item['tag']], item['date'], item['date'], t['title'], lis))

def card(item, k='zh'):
    t = item[k]
    lis = ''.join('<li>%s</li>' % x for x in t['items'][:3])
    return ('<a class="upd-card" href="./changelog.html?lang=zh-CN#%s"><div class="upd-head">'
            '<span class="upd-v">%s</span><span class="upd-tag %s">%s</span>'
            '<span class="upd-date">%s</span></div><h3>%s</h3><ul>%s</ul></a>' % (
                item['v'], item['v'], item['tag'], ui[item['tag']], item['date'], t['title'], lis))

# changelog：版本胶囊同步到最新
p = root / 'changelog.html'
s = p.read_text()
s = re.sub(r'(<span id="latestPill">)[^<]*(</span>)',
           lambda m: m.group(1) + '最新版本 ' + vers[0]['v'] + m.group(2), s, count=1)
p.write_text(s)

# changelog：完整列表
p = root / 'changelog.html'
s = p.read_text()
html = '\n    '.join(block(v) for v in vers)
s = re.sub(r'(<!-- static:begin -->\n)(.*?)(\n    <!-- static:end -->)',
           lambda m: m.group(1) + '    ' + html + m.group(3), s, count=1, flags=re.S)
p.write_text(s)

# intro：最近 4 条
p = root / 'intro.html'
s = p.read_text()
recent = '\n      '.join(card(v) for v in vers[:4])
s = re.sub(r'(<!-- UPDATES:START -->)(.*?)(<!-- UPDATES:END -->)',
           lambda m: m.group(1) + '\n      ' + recent + '\n    ' + m.group(3), s, count=1, flags=re.S)
p.write_text(s)
print('injected %d versions' % len(vers))