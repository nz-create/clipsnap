#!/usr/bin/env python3
"""updates.json → updates.js（补繁体 + 界面词条）。改完更新记录先跑这个，再跑 build-notes.py。"""
import json, pathlib, opencc
cc = opencc.OpenCC('s2twp')
root = pathlib.Path(__file__).parent
d = json.loads((root / 'updates.json').read_text())
def conv(o):
    if isinstance(o, str): return cc.convert(o)
    if isinstance(o, list): return [conv(x) for x in o]
    if isinstance(o, dict): return {k: conv(v) for k, v in o.items()}
    return o
for it in d['versions']:
    it['tw'] = conv(it['zh'])
ui = {
 'zh-CN': {'recent':'最近更新','all':'查看全部更新记录','viewAll':'全部版本记录 →','updated':'更新于',
   'new':'新功能','improve':'改进','fix':'修复','back':'← 返回工作台','work':'打开工作台',
   'navUpdates':'更新','intro':'介绍','latest':'最新版本','items':'项改动',
   'title':'更新记录 · ClipSnap 截影','desc':'ClipSnap 截影的版本更新记录：新增了哪些功能、改进了什么体验、修复了哪些问题，用普通用户看得懂的方式记录每一次变化。',
   'h1':'更新记录','lead':'每一次改动都在这里。按时间从新到旧排列，只讲「你能用到什么」，不写技术细节。'},
 'en': {'recent':'Latest updates','all':'See all releases','viewAll':'All releases →','updated':'Updated',
   'new':'New','improve':'Improved','fix':'Fixed','back':'← Back to the app','work':'Open the app',
   'navUpdates':'Updates','intro':'Intro','latest':'Latest','items':'changes',
   'title':'Release notes · ClipSnap','desc':'Every ClipSnap release in plain language: what was added, what got better and what was fixed — no technical detail.',
   'h1':'Release notes','lead':'Every change in one place, newest first, described by what you can actually do with it.'},
 'ja': {'recent':'最近の更新','all':'すべての更新を見る','viewAll':'すべての更新 →','updated':'更新日',
   'new':'新機能','improve':'改善','fix':'修正','back':'← アプリに戻る','work':'アプリを開く',
   'navUpdates':'更新','intro':'紹介','latest':'最新','items':'件の変更',
   'title':'更新履歴 · ClipSnap','desc':'ClipSnap の更新履歴です。追加された機能、改善された使い勝手、修正された不具合を、専門用語なしでまとめています。',
   'h1':'更新履歴','lead':'すべての変更を新しい順にまとめました。「何ができるようになったか」だけを書いています。'}
}
ui['zh-TW'] = conv(ui['zh-CN'])
d['ui'] = ui
d['latest'] = d['versions'][0]['v']
d['updated'] = d['versions'][0]['date']
(root / 'updates.js').write_text('window.UPDATES = ' + json.dumps(d, ensure_ascii=False, indent=1) + ';\n')
print('updates.js: %d versions' % len(d['versions']))
