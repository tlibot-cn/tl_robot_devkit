# 问题 → 去哪查（knowledge-routing）

> 一条原则：**能在本地查到，就不要问人；本地没有，就如实说没有。**

| 你想知道 | 去哪 |
|---|---|
| 某接口存不存在、签名、参数类型 | `01-头文件/include/tl_api.h` 及各 `tl_*.h` |
| 某接口怎么用、参数单位、返回什么 | `03-文档/*_CPP版.md` / `*_PY版.md` 对应章节（4.x 常规 / 5.x 需 7000） |
| Python 侧返回 tuple 还是 Result | `02-库文件/<平台>/python/tl_interface.pyi` |
| 这接口哪版加的、改过什么 | `03-文档/CHANGELOG.md` |
| 该配哪个控制器/哪个平台 | `00-总览/版本对照表.txt` |
| 机型是 6 轴还是 7 轴、后缀含义 | `00-总览/机型总表.txt` |
| 有没有现成示例 | `04-示例/cpp` 与 `04-示例/py`（同名文件对照） |
| 我是在用哪一代 SDK | `references/version-triage.md` |
| 上电顺序、清错顺序、端口分工 | `03-文档/PY 手册 4.1`（通用规则） |
| 7000 端口能开几个模式 | `03-文档/PY 手册 4.1 §6`、5.1.4、5.1.7、5.2、5.3 |
| 队列运动为什么停在"暂停" | `03-文档/PY 手册 4.18.1` + `tl_interface.pyi` 注解 |
| 报错码 -1..-6 什么意思 | `SKILL.md` 返回码速查；枚举定义在 `include/tl_types.h` |
| 控制器报错/日志 | `log_download_by_quantity`（手册 4.3.1）+ `set_receive_error_or_warnning_message_callback`（4.5.14） |
| Modbus 怎么接夹爪 | 手册 4.17 + `ex_inspire_claw` / `ex_omnipicker_claw` |
| ROS2 话题/服务/Action | 先看 `references/ros2-basics.md`；接口以 `02-ROS2/V3.2.0（当前）/src/tl_ros2_interface/` 为准，不猜服务名 |
| 工艺/选型/操作/保修 | 非二开 → 官网技术支持 0816-2120022 |

## 定位不顺利时的三条纪律

1. **不要凭记忆写接口名**：训练记忆里的接口名与当前版本经常对不上；先 grep 头文件。
2. **不要跨语言推断**：C++ 签名里的 `T&` 出参，在 Python 里可能是 tuple，也可能是原地回填
   —— 看 `.pyi` 或实测。
3. **不要用"应该"**：本地没有的资料，回答"当前未收录 + 建议渠道"，比编一个答案安全。
