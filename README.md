# Signal 17 · 校园信号站

**主题：转发前，先核实。 / Check before you share.**

- 在线阅读：[https://182.255.84.188/article17/](https://182.255.84.188/article17/)
- 离线阅读：保留 `index.html`、`styles.css`、`app.js`、`class-film.js` 和 `assets/` 的相对位置，双击 `index.html`。无需安装软件或运行服务器。
- 换电脑展示时，可[下载离线包](https://182.255.84.188/article17/Signal17-offline.zip)，先完整解压，再打开其中的 `index.html`。维护者可用 `python3 tools/pack_offline.py` 重新打包。
- The site opens directly from disk or from any static HTTPS host. The language menu offers bilingual, Chinese-only and English-only reading. External citations require an internet connection.

## 导览 / Contents

| 板块 | 页面 | 内容 |
| --- | --- | --- |
| Why it matters · 为何重要 | `#why` | 情感诉求；公约解读、两个日常例子、原创海报。 |
| Know the facts · 了解事实 | `#facts` | 权威诉求；三组有来源的问答、两个现实比较和原创信息图。 |
| Try it yourself · 亲自试一试 | `#practice` | 理性诉求；三个情境、逐选项解析、总结与重做。 |
| What you can do · 你可以做什么 | `#action` | 激励诉求；儿童及成人建议、可重复使用的清单、可复制的家庭行动计划。 |
| Sources & credits · 资料来源 | `#sources` | 公约中英文原文、核查方法、真实案例、视觉作品与字体来源。 |
| Campaign film · 倡导短片 | `#film` | 30 秒原创双语字幕图解示范片、台词全文和班级录制脚本。 |

阅读语言与核实清单只保存在当前浏览器；不收集学生姓名、答题记录或账号。

## 发布班级实拍 / Add the class recording

1. 从短片页下载 `assets/class-script.txt`。每人分到一句或半句；五位板块组长检查本组例子和台词。人数较多时增加示例，确保人人发言。
2. 网页管理员或视频负责人剪辑同学们的录制片段，再由网页管理员把获准发布的成片放到 `assets/class-film.mp4`。
3. 在 `class-film.js` 中填写 `src`。需要独立字幕时，可填写 `captions.en` 和 `captions.zh`；本地双击播放时，内嵌在画面里的字幕兼容性最好。
4. 发布更新后的 `class-film.js` 和相应媒体。短片页会在示范片之外显示班级实拍。

The included film is a silent illustrated example. Real student contributions can be added by the class webmaster without changing the layout.

## 编辑 / Editing

- 网页可直接使用。要从源文件重建，在 `tools/build_site.py` 中编辑配对的中英文文案，再运行 `python3 tools/build_site.py`；这会重写 `index.html` 和 `assets/class-script.txt`。也可以直接编辑导出的 HTML，这种情况下请不要再次运行生成器覆盖编辑。
- `styles.css` 定义版式，`app.js` 负责语言选择、章节导航、情境练习与清单。插画均为本地 SVG。字体为本地授权的 WOFF2，许可文件在 `assets/fonts/`。
- `tools/make_film.py` 是可选的示范片制作脚本；成片已随站提供。更新台词并重新制作影片时才需使用。
- 静态部署只需列在“离线阅读”中的文件。不需要部署工具、设计记录、素材邮件或课堂规划文件。

服务器上的 `/article17/` 对应 `/var/www/signal17/current/`，该链接指向 `releases/` 下的发布版本。子目录配置在 `/etc/nginx/snippets/signal17.conf`，原站配置的备份在 `/var/backups/signal17/`。对外提供离线下载时，把最新的 `Signal17-offline.zip` 与 `index.html` 放在一起。
