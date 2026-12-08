# ClipSnap 截影

快速剪辑视频中的片段为动图的在线工具。导入一段视频 → 时间轴框出多段 → 一次导出 GIF / 动态 WebP / APNG / MP4 / iPhone 实况照片。

全程浏览器本地解码与编码，视频不上传；单文件、零依赖，可离线使用。

## 文件

- `intro.html` — 介绍页（功能、格式对比、最近更新、常见问题），四语言
- `changelog.html` — 更新记录页，26 个版本按时间排列，四语言 + SEO（canonical / hreflang / 静态兜底）
- `updates.js` — 面向普通用户的更新文案数据（四语言），两个页面共同读取
- `updates.json` — 上述数据的源文件（只写简体/英/日，繁体由脚本生成）
- `gen-updates.py` — `updates.json` → `updates.js`
- `build-notes.py` — 把中文条目静态注入 `intro.html` 与 `changelog.html`，保证无脚本也能读、搜索引擎能抓
- `index.html` — 主程序，自包含单文件（自研 GIF 编码器 + WebCodecs 编码 + 自写 MP4/WebP/APNG 封装）
- `version.js` — 版本号与更新日志，页面徽标与标题读取它
- `NAMING.md` — 项目说明、命名与版本规则
- `README.md` — 本文件

## 本地运行

直接双击 `index.html` 即可（file:// 下 WebCodecs 也可用）。想走本地服务：

```bash
python3 -m http.server 8080
# 或
npx serve
```

打开 http://localhost:8080

## 部署（Cloudflare Pages）

纯静态，无需构建：构建命令留空或 `exit 0`，输出目录为仓库根目录，上传即可。

本项目不使用 SharedArrayBuffer，因此不需要 COOP / COEP 响应头。

## 功能

- 时间轴拖拽框选多段，边缘可微调、可均分 N 段
- 时间轴缩放 100%–2400%（⌘/Ctrl + 滚轮锚定鼠标位置，− / + / 适配按钮，⌘/Ctrl ±、Shift+Z），刻度随时长自动选步长，最细 0.01s
- 时间轴悬停即预览画面（移出时间轴立即隐藏）
- 画面裁切：自由 / 1:1 / 16:9 / 9:16 / 4:3 / 3:4，可居中、可复位全画面；触屏双指捏合缩放、单指拖动移位
- 时间轴与侧栏片段支持触屏长按（350ms）删除，短按只定位播放时间
- 导出：GIF、动态 WebP、APNG、MP4（H.264）、iPhone 实况照片（JPG + MOV）
- 导出入口紧贴结果栏；结果按批次累积，换格式再导出不会覆盖旧结果，每批带格式徽标、参数、时间与文件数
- 每批可单独打包 ZIP，多批时可打包全部；支持删除单批或清空结果
- 每段独立下载，下载按钮标注真实格式
- 界面语言：简体中文 / 繁體中文 / English / 日本語

## 更新文案的维护

改完产品后按顺序跑三步，再部署：

```bash
# 1. 编辑 updates.json（只写 zh / en / ja 三套，繁体自动生成）
python3 gen-updates.py    # 生成 updates.js（含繁体）
python3 build-notes.py    # 把中文静态注入两个页面
```

`version.js` 里的 `CHANGE_LOG` 是给开发看的流水账，`updates.json` 是给用户看的说法，两者互不影响。

## 版本

当前 `v1.6.19`。语义化版本：X 重构 / Y 新功能 / Z 修复。
