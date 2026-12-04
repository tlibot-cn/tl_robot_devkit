# ROS2 V3（当前）· 暂缓

本目录将收录 `tl_robot_ros2` 的 V3 功能包与文档。当前为空 —— URDF 模型文件正在变更，
避免把「改了模型但没定稿」的版本发出去。

## 接入时按此结构放置

```text
ROS2-V3（当前）/
├── 01-代码包/       src/ 下 10 个功能包
├── 02-文档/         总 README + 各包 README + 接口说明书 + 单位对照表
├── 03-示例/         tl_example / launch 用法
└── 04-版本说明.md   对应 SDK 版本、ROS2 发行版（Humble）、支持的 24 款机型
```

## 接入前必须确认

1. URDF / mesh 已定稿，且 24 款机型配置全部更新完毕；
2. 编译基线：Ubuntu 22.04 + ROS2 Humble；
3. 与 SDK 的对应关系：ROS2 V3 通过 `tl_driver` 调用 SDK，需同时锁定两边版本。
