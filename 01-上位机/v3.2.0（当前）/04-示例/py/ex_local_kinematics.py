#!/usr/bin/env python3
#
# ex_local_kinematics.py
# @brief 本地正逆解示例（Python）—— 展示 RobotModel6 / RobotModel7 用法，纯本地计算、无需控制器
#        覆盖：由 DH 参数构造 6 轴求解器、由连杆参数 + 关节限位构造 7 轴求解器、正解、
#        逆解（参考关节角必填）、6 轴 form 分支枚举、7 轴臂角 ψ（arm_angle_of / 固定臂角
#        逆解）与 7 轴 form 分支枚举、全解枚举 ik_all / 臂角可行区间 arm_angle_ranges /
#        臂角采样 ik_arm_angle_samples、失败状态处理。
# @note 运行步骤
#       运行: python3 ex_local_kinematics.py
#       编译对照: ./ex_local_kinematics（C++ 版示例）
# @attention 全部为纯本地计算：不连接控制器、不发送报文，可直接运行。位姿为基坐标系（BASE）
#            位姿且不含工具手变换（启用工具手后须自行反解工具变换）。入参关节角 / 位姿传 list 或
#            tuple（定长数组按长度校验，长度不符抛 TypeError）；传 VectorDouble 也可，但每次调用
#            多约 5 µs（走通用序列协议）。
# @note 出参：正解返回 (status, pose)、逆解返回 (status, joints)。status 为 KinematicsStatus：
#       OK / SINGULAR_* / BRANCH_SWITCHED 表示成功（奇异类只标记该位形，
#       解仍有效），其余取值表示失败（PARAM_ERR = 入参 / 模型非法），失败时结果为空列表；逆解的
#       第二个位置参数是 reference_joints（必填，无默认值），第三个参数传 IKOptions 控制 form /
#       臂角 / 分支策略等（省略即默认行为，如 kin.ik(pose, ref)）。
#       status 与连接类接口的返回值 Result 是两套枚举，不可跨类型比较：本文件顶层的 PARAM_ERR
#       （来自 `from tl_interface import *`）是 Result 的值（-3），与 KinematicsStatus.PARAM_ERR
#       （-1）不同，`status == PARAM_ERR` 不会报错但恒为假，须比较枚举成员（见下 is_ok）。
#

import math
import platform
import sys
from os import path

# 基于脚本所在目录构建 SDK Python 绑定的绝对路径（与其它 Python 示例一致）
_script_dir = path.dirname(path.abspath(__file__))
if platform.system() == "Windows":
    sys.path.append(path.join(_script_dir, "../../02-库文件/windows/python"))
elif platform.machine() in ("aarch64", "arm64"):
    sys.path.append(path.join(_script_dir, "../../02-库文件/linux-arm64/python"))
else:
    sys.path.append(path.join(_script_dir, "../../02-库文件/linux-x86/python"))

from tl_interface import *  # noqa: E402,F403


def make_dh_links(rows):
    """(a, alpha, d, theta) 行 → DHLink 列表（长度必须等于求解器轴数）"""
    links = []
    for a, alpha, d, theta in rows:
        link = DHLink()
        link.a = a
        link.alpha = alpha
        link.d = d
        link.theta = theta
        links.append(link)
    return links


def make_ik_options(form=0, psi=None):
    """构造 IKOptions：form / 臂角；其余字段保持默认（PREFER_FORM、psi_samples=16（仅 NEAREST 生效））"""
    opts = IKOptions()
    opts.form = form
    if psi is not None:
        opts.arm_angle_rad = psi
    return opts


def is_ok(status):
    """求解是否成功：成功状态均会给出有效出参（奇异类仅标记该位形）"""
    return status in (KinematicsStatus.OK, KinematicsStatus.SINGULAR_WRIST,
                      KinematicsStatus.SINGULAR_ELBOW, KinematicsStatus.SINGULAR_SHOULDER,
                      KinematicsStatus.SINGULAR_ARM_ANGLE, KinematicsStatus.BRANCH_SWITCHED)


def main():
    # ============================================================
    # 1. 6 轴机型：硬编码 DH 值 → DHLink 列表 → 求解器（离线，无控制器）
    # ============================================================
    kin6 = RobotModel6(make_dh_links([
        (0.0, 90.0, 263.0, 0.0),
        (320.5, 0.0, 0.0, 90.0),
        (0.0, 90.0, 0.0, 0.0),
        (0.0, 90.0, 279.5, 0.0),
        (0.0, -90.0, 0.0, 90.0),
        (0.0, 0.0, 161.5, 0.0),
    ]))
    # Python 侧：axes / links / has_limits 是只读属性（不带括号），is_valid / fk / ik 是方法
    print("[6 轴] 轴数=%d（类级访问，编译期固定），模型合法=%s，校验限位=%s"
          % (RobotModel6.axes, kin6.is_valid(), kin6.has_limits))

    # ============================================================
    # 2. 正解：关节角 (deg) → 基坐标系位姿 [X,Y,Z(mm), A,B,C(rad)]
    # ============================================================
    joints = [30.0, 60.0, -30.0, 20.0, 40.0, 50.0]
    status, pose = kin6.fk(joints)
    if status != KinematicsStatus.OK:
        sys.exit("正解失败 (status=%s)" % status)
    print("\n[正解] 关节角 → 位姿")
    print("  关节角 (deg): " + "  ".join("%.4f" % v for v in joints))
    print("  位姿: X=%.4f Y=%.4f Z=%.4f mm, A=%.6f B=%.6f C=%.6f rad"
          % tuple(pose))

    # ============================================================
    # 3. 逆解：位姿 → 关节角
    #    form=0 自动选解（默认 PREFER_FORM：优先沿用参考 form；无同支解或同支距离
    #    > 0.25 rad 时改取更近候选，并返回 BRANCH_SWITCHED）；传上一周期关节角保持连续
    # ============================================================
    status, solved = kin6.ik(pose, joints)
    if not is_ok(status):
        sys.exit("逆解失败 (status=%s)" % status)
    print("\n[逆解] 位姿 → 关节角（参考点 = 上一周期关节角，form=0 自动选解）")
    print("  解出的关节角 (deg): " + "  ".join("%.4f" % v for v in solved))

    # 以全 0 关节角为参考点：reference_joints 为必填参数（无默认值），离线一次性求解可这样传
    status, _ = kin6.ik(pose, [0.0] * kin6.axes)
    print("  零位参考点: status=%s" % status)

    # ============================================================
    # 4. form 分支枚举（仅标准球腕 6 轴支持；编号与控制器 configuration 一致）
    #    6 轴无冗余自由度 → 无臂角概念：此类机型上 arm_angle_of 返回 PARAM_ERR（故此处不演示）
    # ============================================================
    print("\n[分支枚举] 8 个构型分支（同一目标位姿）")
    for form in range(1, 9):
        status, q = kin6.ik(pose, joints, make_ik_options(form))
        if is_ok(status):
            print("  form=%d status=%s J1=%.2f J3=%.2f J5=%.2f"
                  % (form, status, q[0], q[2], q[4]))
        else:
            print("  form=%d status=%s" % (form, status))

    # ============================================================
    # 5. 7 轴机型（S-R-S 构型）：连杆数组 + 关节限位
    # ============================================================
    links7 = make_dh_links([
        (0.0, -90.0, 263.0, 0.0),
        (0.0, 90.0, 0.0, 0.0),
        (0.0, -90.0, 320.5, 0.0),
        (0.0, -90.0, 0.0, -90.0),
        (0.0, 90.0, 279.5, 0.0),
        (0.0, -90.0, 0.0, 90.0),
        (0.0, 0.0, 161.5, 0.0),
    ])
    # 逐轴关节限位（取自控制器关节参数；J4 / J6 为 [-245, 65] 的非对称区间）
    limits = []
    for lo, hi in ((-179.0, 179.0), (-135.0, 135.0), (-179.0, 179.0), (-245.0, 65.0),
                   (-179.0, 179.0), (-245.0, 65.0), (-179.0, 179.0)):
        item = JointLimit()
        item.min, item.max = lo, hi
        limits.append(item)
    kin7 = RobotModel7(links7, limits)
    print("\n[7 轴] 轴数=%d，模型合法=%s，校验限位=%s"
          % (RobotModel7.axes, kin7.is_valid(), kin7.has_limits))

    joints7 = [30.0, 60.0, -30.0, 20.0, 40.0, 50.0, 10.0]
    status, pose7 = kin7.fk(joints7)
    if status != KinematicsStatus.OK:
        sys.exit("7 轴正解失败 (status=%s)" % status)
    status, solved7 = kin7.ik(pose7, joints7)
    print("[7 轴逆解] status=%s" % status)
    print("  解出的关节角 (deg): " + "  ".join("%.4f" % v for v in solved7))

    # ============================================================
    # 5.1 臂角 ψ（仅 7 轴）：关节角 → ψ，以及固定 ψ 逆解
    #     ψ 是冗余自由度的参数（单位 rad，取值域 [-π, π)，π 与 -π 等价）：ψ = 0 表示上臂落在「肩心-
    #     腕心连线 û 与基座 z 轴张成的平面」内、朝 +z 一侧（肘部抬起）；ψ > 0 表示绕 û 按右手方向
    #     （从肩心看向腕心）旋转；任意 2π 等价表示合法。ψ 无定义（û ∥ z、肘全伸/全折）时返回
    #     NO_SOLUTION，此时 arm_angle_of 的第二项为 None。6 轴无冗余自由度 → 返回 PARAM_ERR
    #     （此处不调用）。
    # ============================================================
    status, psi = kin7.arm_angle_of(joints7)
    if status != KinematicsStatus.OK:
        sys.exit("臂角反查失败 (status=%s)" % status)
    print("\n[臂角] 关节角 → ψ: status=%s ψ=%.6f rad（%.4f deg）"
          % (status, psi, math.degrees(psi)))

    # 固定臂角逆解：IKOptions.arm_angle_rad 给数值即按该 ψ 求解（硬约束）
    status, solved_psi = kin7.ik(pose7, joints7, make_ik_options(psi=psi))
    if not is_ok(status):
        sys.exit("固定臂角逆解失败 (status=%s)" % status)
    print("[固定臂角逆解] status=%s" % status)
    print("  解出的关节角 (deg): " + "  ".join("%.4f" % v for v in solved_psi))
    # 反查解出的臂角：应与请求值一致（arm_angle_of 是 ψ 定义的唯一权威实现）
    status_chk, psi_check = kin7.arm_angle_of(solved_psi)
    if status_chk != KinematicsStatus.OK:
        sys.exit("解出关节角的臂角反查失败 (status=%s)" % status_chk)
    if abs(math.remainder(psi_check - psi, 2.0 * math.pi)) > 1e-6:
        sys.exit("固定臂角解自洽失败：反查 ψ=%.9f rad ≠ 请求 ψ=%.9f rad" % (psi_check, psi))
    print("  反查 ψ=%.6f rad（请求 ψ=%.6f rad）" % (psi_check, psi))

    # 固定 ψ 后解为 ≤8 个离散分支，与 8 个 form 一一对应；逐个枚举看哪些 form 有解。
    # 注意：7 轴 form 为本库定义的位序，不保证与控制器 configuration 一致，不可回传到指令配置
    print("\n[固定臂角 + form 枚举] 同一 ψ 下的离散分支")
    for form in range(1, 9):
        status, q = kin7.ik(pose7, joints7, make_ik_options(form, psi))
        if not is_ok(status):
            print("  form=%d status=%s" % (form, status))
            continue
        status_q, q_psi = kin7.arm_angle_of(q)
        if status_q == KinematicsStatus.OK and abs(math.remainder(q_psi - psi, 2.0 * math.pi)) > 1e-6:
            sys.exit("form=%d 解自洽失败：反查 ψ=%.9f rad ≠ 请求 ψ=%.9f rad" % (form, q_psi, psi))
        psi_text = "%.6f rad" % q_psi if status_q == KinematicsStatus.OK else "ψ 无定义"
        print("  form=%d status=%s J=[%s] ψ反查=%s"
              % (form, status, " ".join("%.1f" % v for v in q), psi_text))

    # ============================================================
    # 5.2 便捷入口：全解枚举 / 臂角可行区间 / 臂角采样
    #     三者出参为 list，条数随位姿与限位而变（不是定长），免去「逐 form 循环 + 逐 ψ 试解」
    # ============================================================
    # ik_all：一次给全同一 ψ 上的全部分支（≤8 支），等价于上面逐 form 循环但一次给全
    status, sols = kin7.ik_all(pose7, arm_angle_rad=psi)
    if not is_ok(status):
        sys.exit("ik_all 失败 (status=%s)" % status)
    print("\n[全解] ik_all: status=%s 支数=%d" % (status, len(sols)))
    for s in sols:
        print("  form=%d J=[%s] ψ=%.6f status=%s 越限关节=%d"
              % (s.form, " ".join("%.1f" % v for v in s.q), s.arm_angle_rad, s.status,
                 s.limit_joint))

    # arm_angle_ranges：每个 form 在 ψ 上的可行闭区间（避障 / 避开限位主入口；同 form 可有多段）
    status, ranges = kin7.arm_angle_ranges(pose7)
    if not is_ok(status):
        sys.exit("arm_angle_ranges 失败 (status=%s)" % status)
    print("[臂角可行区间] 段数合计=%d" % len(ranges))
    for r in ranges[:12]:
        print("  form=%d ψ∈[%.4f, %.4f] rad 端点原因 lo=%s hi=%s 绑定关节 lo=%d hi=%d"
              % (r.form, r.lo, r.hi, r.lo_reason, r.hi_reason, r.lo_joint, r.hi_joint))
    if len(ranges) > 12:
        print("  ...（共 %d 条，示例仅打印前 12 条）" % len(ranges))

    # ik_arm_angle_samples：在 ψ 区间上按步长采样求支（离散采样、非全集；全周即 lo=-π, hi=π）
    status, samples = kin7.ik_arm_angle_samples(pose7, -math.pi, math.pi, 0.5)
    if not is_ok(status):
        sys.exit("ik_arm_angle_samples 失败 (status=%s)" % status)
    print("[臂角采样] 全周 step=0.5 rad: 条数=%d（每采样点 ≤8 支）" % len(samples))

    # ============================================================
    # 6. 失败语义：目标不可达 → status=UNREACHABLE、joints 为空列表
    #    返回值只有 status 一个通道：OK / SINGULAR_WRIST 等成功状态，其余为失败原因
    # ============================================================
    far = [3000.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    status, joints_out = kin7.ik(far, joints7)
    print("\n[失败语义] 不可达目标: status=%s joints=%s（失败时为空列表）"
          % (status, joints_out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
