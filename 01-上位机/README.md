# 01-上位机（上位机 SDK）

本目录只放"上位机程序直接调用"的 SDK 交付物，按**版本**分目录。

```text
01-上位机/
└── v3.2.0（当前）/          ← 新建项目一律用这个
    ├── 01-头文件/           C++ 对外头文件（namespace tl，自包含）
    ├── 02-库文件/           按平台：linux-x86 / linux-arm64 / windows（含 debug）
    ├── 03-文档/             CPP / PY 接口手册（PDF + Markdown）、用户手册、CHANGELOG
    └── 04-示例/             cpp/ 与 py/，各自带构建/运行说明
```

## 选型口诀

1. 先定**语言**：C++ 还是 Python（两套 API 名称一致，返回值形态不同）。
2. 再定**平台**：Linux x86_64 / Linux ARM64 / Windows x64。
3. **Python 必须 3.10**；Windows Debug 库只给 C++ 用。

## 不要做的事

- 不要把旧版 `nrc_*` 头文件/库与本目录的 `tl_*` 混放（本 devkit 不收录旧版）。
- 不要改头文件或库文件；需要适配就改自己的工程配置。
- 不要跨平台混用库（ARM64 与 x86_64、Debug 与 Release）。
