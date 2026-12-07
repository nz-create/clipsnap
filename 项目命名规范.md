# ClipSnap 截影｜项目说明与命名规范

## 一、项目是什么

**ClipSnap（截影）** 是一款快速剪辑视频中的片段为动图的工具：导入一段视频，在时间轴上框出若干片段，一次导出成 GIF、动态 WebP、APNG、MP4 或 iPhone 实况照片。

- 全程在浏览器本地解码与编码，**视频不上传**，可离线用
- 单文件 `index.html`，零外部依赖、零网络请求（`version.js` 仅提供版本号与日志）
- 支持画面裁切（自由 / 1:1 / 16:9 / 9:16 / 4:3 / 3:4）
- 四种界面语言：简体中文 / 繁體中文 / English / 日本語

## 二、命名规范

### 基础信息

| 层级 | 取值 | 用在哪 |
|---|---|---|
| 机器标识 | `clipsnap` | 仓库名、文件夹、域名、URL 路径 |
| 展示名 | `ClipSnap` | 页面标题、Logo、界面品牌 |
| 中文名 | `截影` | 副标题、中文文案 |
| 代码标识 | `clipSnap` / `ClipSnap` / `CLIP_SNAP_*` | 变量 / 类 / 常量 |

### 大小写规则

1. 仓库名、文件夹、文件名、域名：**全小写**，短横线分隔，禁止空格、大写、下划线
   - ✅ `clipsnap`、`clip-snap`
   - ❌ `ClipSnap`、`clip_snap`
2. 页面展示、Logo、标题：首字母大写 `ClipSnap`，中文 `截影`
3. 代码：普通变量小驼峰、类大驼峰、常量全大写下划线

### 版本规则（语义化 vX.Y.Z）

- **X** 大版本：架构或核心能力重构
- **Y** 功能：新增可见功能
- **Z** 修复：缺陷修复、布局与文案调整

硬性要求：`version.js` 的 `APP_VERSION`、页面徽标、更新日志三处必须同步。

### 文件与导出产物

- 主文件：`index.html`
- 导出文件：`<原视频名>_clip01.gif`、`<原视频名>_clip01_live.jpg/.mov`
- 打包：`<原视频名>_clips.zip`

## 三、SEO 与多语言约定

- 页面 `lang` 随语言切换（`zh-CN` / `zh-TW` / `en` / `ja`）
- `title`、`meta description`、`og:title`、`og:description` 按语言同步更新
- 结构化数据：`SoftwareApplication` JSON-LD
- 语言选择写入 `localStorage`；首次访问跟随浏览器语言
- 文案抽离到 i18n 字典，UI 不写死单语文本

## 四、部署

静态托管即可（Cloudflare Pages / Vercel / Netlify / 任意静态服务器）：

- 构建命令留空或 `exit 0`，输出目录为仓库根
- 本项目**不依赖** SharedArrayBuffer / 多线程 WASM，无需配置 COOP / COEP 头；若以后引入多线程 WASM 才需要加

## 五、避坑

- 命名不要局限为 GIF 工具，产品还支持实况、WebP、APNG、短视频
- 避免与知名工具重名
- 资源路径一律相对路径，保证任意子目录部署可用