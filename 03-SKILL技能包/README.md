# 03-SKILL技能包

给「用 AI 助手做天链机械臂上位机二次开发」的人和 Agent 用的上路包。

## 内容

```text
03-SKILL技能包/
├── tl-robot-dev/                 技能本体（规范路径）
│   ├── SKILL.md                主文件：九步流程 + 排障 + 硬约束速查
│   ├── references/             8 件：版本分诊 · 资料地图 · 问题索引 · 避坑 · 验证 · 单位约定 · ROS2 事实 · 问题台账
│   ├── scripts/                9 个脚本 + README + 基线
│   └── assets/                 最小 C++ / Python 工程模板
├── AGENTS.md                   通用规则（给不支持技能的平台，复制到项目根）
├── 投放说明.md                  各平台放哪里
├── 安装与取包.md                取包 / 安装 / 校验 / 更新；含「让 AI 自己装」提示词
├── 文件清单与校验值.md           逐文件字节数与 SHA256（自动生成）
├── Ubuntu-验证清单.md            Linux 侧验证步骤与通过判据（Windows 侧见 scripts/README.md）
├── tl-robot-dev-单文件版.md       全部内容合并成一个文件（只想读不想装）
├── tl-robot-dev.tar.gz           打包件（解包即得整个目录）
└── _维护/                      仓库内部工具（不随技能分发）
    ├── gen_manifest.py         生成/核对 清单、单文件版、tar.gz；同步零安装位
    ├── run_evals.py            金标准问答（自动校验 + 人工核对清单）
    └── evals/cases.json        用例集
```

## 零安装位

devkit 根已内置 `.agents/skills/tl-robot-dev/`，与 `tl-robot-dev/` **同源同内容**
（Cursor / Kilo Code / OpenHands / CodeBuddy 等会自动识别），clone 下来即可用。

## 不含什么

- 不含工程副本：头文件 / 库 / 示例全部复用 `01-上位机/` 现成资源。
- 不含网络上报：问题只记本地台账（见 `tl-robot-dev/references/feedback.md`）。

## 当前版本

- 技能 **v0.1.10**｜对应 SDK **V3.2.0**｜ROS2 **V3.2.0 源码已收录**｜控制器 **24.10.0-20261112150423**
- 覆盖范围：流程只覆盖上位机 SDK（C++ / Python）；ROS2 源码可查，流程待 v0.2。
