# ClipSnap 撷帧

视频片段批量导出工具。导入一段视频 → 在时间轴上拖出多个片段 → 一次导出成 GIF / 动态 WebP / APNG / MP4 / iPhone 实况照片。

## 文件

- `index.html` — 主程序，**单文件自包含**，零外部依赖、零网络请求，视频不上传
- `version.js` — 版本号与更新日志（迭代时改这里，页面徽标与标题会跟随）
- `项目命名规范.md` — 四层命名与版本规则
- `README.md` — 本文件

## 本地运行

`.html` 直接双击就能用；若要用本地服务：

```bash
python3 -m http.server 8080
# 或
npx serve
```

浏览器打开 http://localhost:8080

## 部署（Cloudflare Pages）

静态托管，纯前端，无需构建：构建命令留空 / `exit 0`，输出目录为仓库根目录。

如需多线程 WebAssembly（本项目不依赖），才需要额外响应头：

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

## 版本

当前 `v1.5.3`。语义化：X 重构 / Y 新功能 / Z 修复。
