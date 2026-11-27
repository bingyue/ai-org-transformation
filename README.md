<p align="center"><img src="site/assets/book-cover.png" width="260" alt="智能的再分工第二版封面"></p>

<h1 align="center">智能的再分工</h1>
<p align="center">AI 时代的 FDE 转型与组织管理变革</p>
<p align="center"><strong>邴越 · 越哥聊AI</strong><br>FDE前线 · FDE中国</p>
<p align="center">四篇十二章 · 全文阅读 · 方法框架 · 实践工具 · 社区共建</p>

以《智能的再分工》为起点，研究和实践 AI 时代的组织变革。这里既是一部书的阅读网站，也是一套持续积累的方法与工具。

## 本地阅读网站

网站提供第二版十二章正文、章节侧栏、本页目录、全文搜索、深浅主题、最近阅读入口、阅读进度与打印样式，支持手机浏览。当前仅提供本地构建，未部署。

环境：Python 3.9+。在仓库根目录执行：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_site.py
.venv/bin/python -m http.server 8000 --directory site/dist
```

打开 http://localhost:8000 。搜索需要通过 HTTP 服务使用。构建产物位于 `site/dist/`，已加入忽略规则。

## 作者与内容品牌

**邴越｜越哥聊AI｜FDE前线｜FDE中国**

围绕 AI 时代的组织变革、FDE 实践与人机协作整理问题、方法和经验。欢迎通过 [Issues](https://github.com/bingyue/ai-org-transformation/issues) 提交勘误与交流实践。

## 项目结构

```text
site/content/     第二版十二章正文（保留权利）
site/assets/      封面、网站样式与交互
scripts/          静态站点构建与检查
book/             书籍介绍与阅读指南
frameworks/       四份方法框架
toolkits/         六份实践工具
cases/            案例模板与虚构演示
```

检查构建结果：`.venv/bin/python scripts/check_site.py`。

网站设计参考 [CodexGuide](https://github.com/freestylefly/CodexGuide) 的文档导航与学习入口组织方式；本站代码与视觉独立实现，未复制其内容或品牌。

## 从这里开始

| 你的角色 | 建议路径 |
|---|---|
| 企业管理者、业务负责人 | [组织诊断](toolkits/organization-assessment.md) → [试点立项](toolkits/pilot-charter.md) → [试点评估](toolkits/pilot-evaluation.md) |
| 组织发展、人力资源负责人 | [岗位重构](frameworks/role-redesign.md) → [职责矩阵](toolkits/human-ai-responsibility-matrix.md) |
| FDE、转型负责人 | [任务盘点](toolkits/task-inventory.md) → [协作设计](frameworks/human-ai-collaboration.md) → [90 天路线图](toolkits/transformation-roadmap.md) |
| 书籍读者 | [书籍介绍](book/README.md) → [阅读指南](book/reading-guide.md) → [勘误](book/errata.md) |

初次使用请阅读[入门说明](docs/getting-started.md)。六个问题领域见[知识框架](docs/framework.md)，完整导航见[文档目录](docs/README.md)。

## 当前内容

首版包含四份方法框架、六份可填写工具、一个虚构演示案例，以及勘误和贡献流程。模板尚未经实际组织验证，不代表已经取得实施效果。参见[路线图](docs/roadmap.md)。

书籍介绍是原创摘要；六领域分类、模板和演示案例是项目新增实践材料，不是书籍章节或原文复刻。网站收录第二版十二章正文，不包含 PDF；书稿和封面保留权利。

## 参与贡献

欢迎提交勘误、工具反馈和经授权脱敏的案例。请先阅读[贡献指南](CONTRIBUTING.md)与[行为准则](CODE_OF_CONDUCT.md)。

## 授权

本项目新创作文档与模板采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。完整书稿、PDF、封面、第三方材料和商标不在授权范围内，详见 [LICENSE](LICENSE)。
