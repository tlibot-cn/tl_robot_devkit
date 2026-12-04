# 02-ROS

状态：**暂缓接入** —— V3 的 URDF 模型正在变更，等模型定稿后再纳入本 devkit。

```text
02-ROS/
└── ROS2-V3（当前）/    新版 Web 示教器机型，REP 103 单位（m / rad）—— 未来主线
```

## V2 / V3 互不兼容

| 版本 | 适用机型 | 单位口径 | 本 devkit |
|---|---|---|---|
| **V3** | 新版 Web 示教器机型 | REP 103：m / rad | 未来主线（暂缓） |
| V2 | 老 PC 示教器机型 | mm + 度 | 不纳入 |

判断依据：控制器上跑的是 PC 客户端（V2）还是浏览器网页版示教器（V3）。
两者 API 头文件、服务/话题集合、单位口径都不同，**装错会导致接口与单位全错**。

## 现有素材位置（本机，未入库）

`~/tl_robot_ros2`（V3 主线，10 个功能包）：

`tl_bringup` · `tl_description` · `tl_driver` · `tl_gazebo` · `tl_moveit2_config` ·
`tl_ros2_interface` · `tl_hardware` · `tl_teleop` · `tl_teleop_f710` · `tl_example`

与二次开发最相关的两份文档（将来入库到 `ROS2-V3（当前）/02-文档/`）：

- `tl_driver/doc/tl_driver接口说明书.md` —— 话题 / 服务 / Action 逐条
- `tl_driver/doc/tl_driver单位对照表.md` —— REP 103 ↔ 控制器单位换算

## 技能包当前口径

`SKILL.md` 的通道分诊里，ROS2 标注为「后续版本」；v0.1 不引导客户走 ROS 通道。
接入完成后升 v0.2，并补 `references/doc-map.md` 的 ROS 部分。
