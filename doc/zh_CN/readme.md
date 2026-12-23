# Lattes2Orcid — 用户手册

**版本 1.0.0** · 作者：**Melhym Quemel** — <mpquemel@gmail.com> · [项目主页](https://github.com/mpquemel/lattes2orcid)

## 1. 简介

**Lattes2Orcid** (`lattes2orcid`) 可将 **Lattes Curriculum**（巴西 CNPq）的 XML 转换为三个文件，帮助将研究人员的数据导入 **ORCID**：

1. **包含出版物的 BibTeX (`.bib`)** — 用于导入 ORCID 的 **Works** (Works → Add → Add BibTeX)。只有文献类成果会写入此文件。
2. **ORCID 3.0 XML**（包含教育背景和工作经历） — 用于 ORCID API 或作为结构化参考资料。
3. **无障碍 HTML 指南** — 包含可直接手动填写到 ORCID 中的 Education 和 Employment 数据，采用标题结构排版，NVDA 可使用 **H**、**K** 和方向键进行浏览朗读。

主要目标是将**出版物**与**所属机构信息**分离，避免 Lattes 条目在 ORCID 中显示为“其他作品（other works）”的常见问题。

## 2. 系统要求

- **NVDA 2026.1 或更高版本** (Python 3.13, 64-bit)。
- **Windows 10 或更高版本**。
- **您的 Lattes Curriculum 导出 XML 文件**（从 CNPq Lattes 平台下载）。
- XML 文件所在文件夹的写入权限（三个文件将创建在同一目录下）。
- **无需网络连接。**

## 3. 安装

1. 下载 `lattes2orcid-1.0.0.nvda-addon` 安装包。
2. 直接打开该文件，或前往 **NVDA 菜单 → 工具 → 插件商店 → 从外部源安装** 并选择已下载的文件。
3. 确认安装提示，并在提示时重启 NVDA。
4. 按 **NVDA+Shift+Alt+L** 开始使用。

如需日后移除：**NVDA 菜单 → 工具 → 插件商店 → 已安装的插件 → Lattes2Orcid → 移除**。

## 4. 命令与键盘快捷键

| 快捷键 | 分类 | 操作 |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | 打开文件选择对话框以选择 Lattes XML 文件。 |

> **注意：** 在早期版本中，快捷键为 **NVDA+L**，但在 NVDA 的 *Laptop* 键盘布局中，这是朗读当前行的原生命令。为避免此冲突，快捷键已更改为 **NVDA+Shift+Alt+L**。您可以在 **NVDA 菜单 → 选项 → 按键与手势 → Lattes2Orcid** 中设置任意其他手势。

## 5. 分步使用指南

1. 从 CNPq Lattes 平台导出您的 Lattes Curriculum XML 文件并保存到电脑上（例如 `4629884576807167.xml`）。
2. 按 **NVDA+Shift+Alt+L**。文件选择对话框将会打开。
3. 选择 XML 文件并按 **Enter**。
4. 插件会朗读 `正在将 Lattes 转换为 ORCID...` 并在后台运行。
5. 转换完成后，将在 **XML 文件所在的同一文件夹中** 创建三个文件：

| 文件 | 内容 |
|---|---|
| `<名称>_publicacoes.bib` | 包含出版物的 BibTeX（用于导入 ORCID Works） |
| `<名称>_orcid_afiliacoes.xml` | 包含 Education 和 Employment 的 ORCID 3.0 XML |
| `<名称>_guia_orcid.html` | 供手动填写的无障碍 HTML 指南 |

6. NVDA 会朗读 `已完成：N 篇出版物，M 条所属机构记录。` 并显示一份包含条目数量和各文件路径的报告，同时询问您是否要打开该文件夹。选择 **是** 即可在 Windows 资源管理器中打开该文件夹。

### 5.1 真实履历示例

使用 XML 文件 `4629884576807167.xml`（包含 7 篇出版物、6 条教育背景记录和 8 条工作经历记录）时，插件会创建：

- `4629884576807167_publicacoes.bib` — 7 条 BibTeX 记录（`@article`、`@inproceedings`、`@incollection`、`@mastersthesis` 等）；
- `4629884576807167_orcid_afiliacoes.xml` — 6 条教育背景记录和 8 条工作经历记录；
- `4629884576807167_guia_orcid.html` — 包含相同数据的指南。

> **提示：** HTML 指南中会直接注明对应的 `.bib` 文件名（例如 `4629884576807167_publicacoes.bib`），因此在 ORCID 中选择文件时不会产生混淆。

### 5.2 转换为 BibTeX 的内容

| Lattes 成果类型 | BibTeX 类型 |
|---|---|
| 期刊论文 | `@article` |
| 会议论文（论文集） | `@inproceedings` |
| 图书章节 | `@incollection` |
| 图书 | `@book` |
| 报纸/杂志文章 | `@article` |
| 博士论文 / 硕士论文 | `@phdthesis` / `@mastersthesis` |

每条记录包含标题、年份、作者（转换为 `姓, 名` 格式）、期刊名/会议录名、卷、期（分册或丛书号）、页码、ISSN、DOI、URL 以及备注（如有，包含 ISBN、日期或性质）。

> **注意：** 仅转换文献类成果。技术类成果（软件、专利、产品）不包含在此版本中。

### 5.3 写入 ORCID XML 和 HTML 指南的内容

- **Education：** 本科、专科进修、硕士、博士、博士后、专业硕士 — 包含机构、专业/课程、开始和结束年份（在读时结束年份为空）。
- **Employment：** 机构和职务（按此顺序使用 Lattes 填写字段 `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`、`ENQUADRAMENTO-FUNCIONAL`、`OUTRO-VINCULO-INFORMADO`、`TIPO-DE-VINCULO`；会忽略 `LIVRE` 等 Lattes 占位值）。

> **注意：** ORCID **网页界面**不支持导入 Education 和 Employment 的 XML 文件。请使用 **HTML 指南**手动填写 — 指南按 Organization、Department、Degree/Role、Start 和 End 列出每条记录，方便直接复制和粘贴。XML 文件可供 ORCID API 使用或作为结构化参考。

## 6. 配置

本插件没有设置面板，没有任何需要配置的选项。您可以在 **NVDA 菜单 → 选项 → 按键与手势 → Lattes2Orcid** 中更改快捷键。

## 7. 隐私

本插件离线运行：仅读取您选择的 XML 文件，并在同级目录下写入这三个文件。它不会连接互联网，也不会向任何地方发送数据。

## 8. 故障排除

- **“请选择 Lattes XML 文件”** — 对话框打开时为空；请确认 XML 文件已保存在磁盘上。
- **“XML 中未找到任何条目。”** — 该文件不是 Lattes Curriculum XML，或不包含文献类成果/所属机构记录；请在 Lattes 平台上确认导出操作。
- **“转换出错。请查看日志。”** — XML 文件已损坏或文件夹没有写入权限；请在 NVDA 日志中查看详细信息（**NVDA 菜单 → 工具 → 查看日志**）。
- **“无法在此模式下写入磁盘。”** — NVDA 处于安全模式或当前配置下无法写入；请在常规会话中执行操作。
- **快捷键无响应** — 请在 **按键与手势** 中确认手势设置，并确认插件已启用。
- **条目在 ORCID 中显示为“其他作品（other works）”** — 这正是本插件要解决的问题：请仅在 **Works** 中导入 `.bib` 文件，并使用 HTML 指南手动填写 Education/Employment。

## 9. 版本历史

### 1.0.0

- 初始版本发布。
- 将 Lattes XML 转换为 BibTeX（出版物）、ORCID 3.0 XML（教育背景/工作经历）和无障碍 HTML 指南。
- 支持 ISSN 和 DOI 处理、Lattes 占位值过滤、博士后和专业硕士支持。
- 界面与手册已翻译为 17 种语言。

## 10. 许可证

GPL v2 — 与 NVDA 相同的许可证。

## 11. 致谢

- 作者：Melhym Quemel — <mpquemel@gmail.com>
