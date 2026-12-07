# The Archive 维护指南

这里记录了「如何新增、修改和发布文章」，以及仓库的长期维护规则。
如果你只想知道「怎么发一篇新文章」，直接看下面的 **快速上手**。

---

## 快速上手：发布一篇文章

1. **新建文章文件夹**（放素材）：`Archives/文章名/`
2. **写入文章 HTML**：从根目录的 `article-template.html` 复制一份，
   放在你新建的文件夹里，命名成能看懂的名字，例如
   `Archives/文章名/article.html`。
3. **填写头部 meta 信息**（GitHub Action 靠它更新首页索引）：

   | meta 字段 | 作用 | 必填 |
   |---|---|---|
   | `article-title` | 标题 | ✅ |
   | `article-date` | 日期，格式 `YYYY-MM-DD` | ✅ |
   | `article-category` | 分类：`math` / `cs` / `ai` / `essay` … | ✅ |
   | `article-author` | 作者 ID（对应 `authors/` 下的目录） | 建议 |
   | `article-excerpt` | 首页显示的简介 | 建议 |
   | `article-tag` ×N | 标签，可多个 | 可选 |
   | `article-symbol` | 首页上的装饰符号 | 可选 |
   | `article-cover` | 封面图，相对文章 HTML 的路径 | 可选 |
4. **用好公式与图片**：模板已内置 MathJax 和统一的视觉样式，
   资源（图片、附件）放进文章自己的文件夹里。
5. **提交并推送**（用 GitHub Desktop 最省心）：
   - 勾选改动 → 填提交信息（推荐 `Add article: 文章标题`）→ Commit
   - 点击 **Push origin**（推送）
6. **等 GitHub Action 自动更新索引**：推送 `main` 后，
   `.github/workflows/update-posts.yml` 会自动重新生成 `posts.json`，
   首页就会显示新文章。无需手动改 `posts.json`。

> 注意：提交信息里推荐带上「改动类型」前缀，方便日后回溯（见下面规范）。

---

## 文章规范

- **一个文章 = 一个文件夹**，放在 `Archives/` 下，文件夹内放该文章的所有
  HTML、图片、附件。不要跨文件夹引用素材，避免链接失效、迁移困难。
- **统一入口文件**：一个文件夹只保留一篇主文章 HTML。生成脚本会按此顺序识别：
  1. `article.html`
  2. `index.html`
  3. 文件夹内第一个 `.html` 文件
  所以请用 `article.html` 或 `index.html` 作为主文件名。
- **日期**统一用 `YYYY-MM-DD`，不要混用 `2026.9.7`、`9/7` 之类格式（旧目录
  里的 `2026.9.8` 这类后缀建议新文章不要再用了）。
- **分类**（category）使用小写英文标识，便于筛选。常用的：
  `math` 数学 / `cs` 计算机 / `ai` AI / `essay` 随笔。
- **封面图**：优先给 `article-cover` 填一张图，它会出现在首页。

---

## 作者（Author）

每个作者在 `authors/<作者ID>/` 下有自己的文件夹和主页，例如：

```
authors/AsakaMath/
├── AsakaMath.html   # 作者主页（侧边栏会自动读取 ../authors/作者名.html）
└── AsakaMath.jpg
```

新增作者：在 `authors/` 下新建一个 ID 目录，放上主页 HTML 和头像。
文章 meta 里的 `article-author` 填这个 ID 即可关联到作者主页。

---

## Git 工作流规范

### 分支策略
- 日常改动直接在 `main` 上提交即可（本项目是个人归档，单分支够用）。
- 只有在做较大改动或多人协作时，才建议开 `feature/` 或 `fix/` 分支。

### 提交信息风格
推荐使用简短前缀，一眼看清每次提交的性质：

| 前缀 | 用途 | 示例 |
|---|---|---|
| `Add article: ` | 新增一篇文章 | `Add article: 拓扑学基础` |
| `Update article: ` | 修改某篇文章内容 | `Update article: 级数笔记` |
| `Add author: ` | 新增作者 | `Add author: Alice` |
| `Fix: ` | 修复问题 | `Fix: 首页封面路径错误` |
| `Chore: ` | 杂务（脚本、清理、配置） | `Chore: 加入 .gitignore` |
| `Update article index` | 索引更新（GitHub Action 自动用） | — |

### 提交节奏
- 一次提交只做一件事。新文章一个提交，修改文章一个提交，工具改动单独一个提交。
- 例：发布一篇新文章可能拆成
  `Chore: ...（脚本）` 和 `Add article: 文章名`，各归各的。

### 推送前
- 推送前先 **Fetch origin** 拉取远程最新内容，有冲突先在本地解决再推。
- 看到有 `.DS_Store` 之类的系统文件被改动时，**不要提交它们**
  （仓库已用 `.gitignore` 屏蔽；也请留意别手动 `git add .` 把它们带进去）。

---

## 工具与自动化

- `scripts/generate_posts.py` — 扫描 `Archives/` 生成 `posts.json`（GitHub Action 用它）。
- `scripts/publish.py` — 本地发布助手：
  - `python3 scripts/publish.py` 只重新生成 `posts.json`（检查用）
  - `python3 scripts/publish.py --commit` 生成并自动提交索引（不推送，推送仍用
    GitHub Desktop）
- `.github/workflows/update-posts.yml` — 每次推送到 `main` 自动重建索引。

### 为什么「推送」交给 GitHub Desktop？
本机命令行访问 GitHub 需要登录凭证；用 GitHub Desktop 登录后推送最省心。
这也是本仓库的推荐方式：**本地生成好、用 GitHub Desktop 推**。

---

## 常见问题

**问：我改了文章，首页怎么没更新？**
答：确认已经 push 到 `main`，并且等 GitHub Action 跑完（一般几十秒）。
索引更新是自动的，不要手动去编辑 `posts.json`（会被 Action 覆盖）。

**问：加了文件夹，但首页没出现。**
答：检查主文章 HTML 是否放对了（见「文章规范」），且 `article-title` 和
`article-date` 都填了。生成脚本会跳过缺 title/date 的文件夹。

**问：git 提示有一堆 `.DS_Store` 改动要提交。**
答：忽略它们。这些是 macOS 系统垃圾文件，不需要也不应该提交
（`.gitignore` 已屏蔽，历史上误入库的也已清理）。
