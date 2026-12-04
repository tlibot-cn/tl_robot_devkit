/**
 * ex_local_kinematics.cpp
 * @brief 本地正逆解示例 —— 展示 RobotModel<DOF> 类模板用法（纯本地计算，无需连接控制器）
 *        覆盖：由 DH 参数构造 6 轴求解器、由连杆参数 + 关节限位构造 7 轴求解器、
 *        正解、逆解（参考关节角必填）、6 轴 form 分支枚举、臂角 ψ（arm_angle_of /
 *        固定臂角逆解）与 7 轴 form 分支枚举、全解枚举 ik_all / 臂角可行区间
 *        arm_angle_ranges / 臂角采样 ik_arm_angle_samples、失败状态处理。
 * @note 运行步骤
 *       编译: cd examples/cpp && cmake --preset linux-native && cmake --build --preset linux-native
 *       运行: ./build/linux-native/ex_local_kinematics
 * @note 返回值：正逆解都返回 KinematicsStatus——OK / SINGULAR_WRIST / BRANCH_SWITCHED 及
 *       IKOptions 细化成功状态（各奇异类型）为成功，其余取值为失败原因（PARAM_ERR
 *       = 入参 / 模型非法），失败时出参不被改写。
 *       逆解的 ref_joints 为必填参数（无默认值）：只想指定 form 时仍须显式传参考点，离线一次性求解可传关节角零位。
 * @attention 全部为纯本地计算：不连接控制器、不发送报文，可直接运行。位姿为基坐标系（BASE）
 * 位姿且不含工具手变换；与控制器对表前须先把工具手切回 0 或自行反解工具变换。
 */

#include <array>
#include <cmath>
#include <cstddef>
#include <iomanip>
#include <iostream>
#include <vector>

#include "tl_api.h"

namespace
{

/** 打印关节角（deg） */
void print_joints(const char *tag, const double *joints, int count)
{
  std::cout << "  " << tag << ": ";
  std::cout << std::fixed << std::setprecision(4);
  for (int i = 0; i < count; ++i)
  {
    std::cout << (i == 0 ? "" : "  ") << joints[i];
  }
  std::cout << std::endl;
}

/** 打印位姿 [X,Y,Z(mm), A,B,C(rad)] */
void print_pose(const char *tag, const std::array<double, 6>& pose)
{
  std::cout << "  " << tag << ": X=" << std::fixed << std::setprecision(4) << pose[0]
            << " Y=" << pose[1] << " Z=" << pose[2] << " mm, A=" << std::setprecision(6) << pose[3]
            << " B=" << pose[4] << " C=" << pose[5] << " rad" << std::endl;
}

/** 求解是否成功：成功状态均会写出出参（奇异类标记解仍有效） */
bool is_ok(tl::KinematicsStatus status)
{
  using KS = tl::KinematicsStatus;
  return status == KS::OK || status == KS::SINGULAR_WRIST || status == KS::SINGULAR_ELBOW ||
         status == KS::SINGULAR_SHOULDER || status == KS::SINGULAR_ARM_ANGLE ||
         status == KS::BRANCH_SWITCHED;
}

/** ψ 可行区间端点原因的短名 */
const char *bound_name(tl::ArmAngleBound bound)
{
  switch (bound)
  {
  case tl::ArmAngleBound::WRAP:
    return "WRAP";
  case tl::ArmAngleBound::JOINT_LIMIT:
    return "JOINT_LIMIT";
  case tl::ArmAngleBound::SINGULAR:
    return "SINGULAR";
  case tl::ArmAngleBound::NONE:
  default:
    return "NONE";
  }
}

} // namespace

int main()
{
  // ============================================================
  // 1. 6 轴机型：硬编码 DH 表 → 连杆数组 → 求解器（离线，无控制器）
  // ============================================================
  // 6 轴 DH（a, alpha, d, theta，单位 mm / deg）——离线直接填表构造求解器；
  // 有控制器时用 tl::make_model(socket_fd, kin6) 一步读控制器 DH 与逐轴关节限位构造（本示例离线运行，故填表）
  const double dh_rows[6][4] = {
      {0.0, 90.0, 263.0, 0.0}, // J1
      {320.5, 0.0, 0.0, 90.0}, // J2
      {0.0, 90.0, 0.0, 0.0},   // J3
      {0.0, 90.0, 279.5, 0.0}, // J4
      {0.0, -90.0, 0.0, 90.0}, // J5
      {0.0, 0.0, 161.5, 0.0},  // J6
  };
  tl::RobotModel<6>::Links links6{};
  for (std::size_t i = 0; i < links6.size(); ++i)
  {
    links6[i] = tl::DHLink{dh_rows[i][0], dh_rows[i][1], dh_rows[i][2], dh_rows[i][3]};
  }

  tl::RobotModel<6> kin6(links6);
  std::cout << "[6 轴] 轴数=" << tl::RobotModel<6>::axes
            << "（类级访问，编译期固定），模型合法=" << std::boolalpha << kin6.is_valid()
            << "，校验限位=" << kin6.has_limits() << std::endl;

  // ============================================================
  // 2. 正解：关节角 (deg) → 基坐标系位姿 [X,Y,Z(mm), A,B,C(rad)]
  //    入参 / 出参都是定长 std::array，接口不分配内存、不抛异常
  // ============================================================
  tl::RobotModel<6>::Joints joints = {30.0, 60.0, -30.0, 20.0, 40.0, 50.0};
  tl::RobotModel<6>::Poses pose{};
  if (kin6.fk(joints, pose) != tl::KinematicsStatus::OK)
  {
    std::cerr << "[ERROR] 正解失败" << std::endl;
    return -1;
  }
  std::cout << "\n[正解] 关节角 → 位姿" << std::endl;
  print_joints("关节角 (deg)", joints.data(), tl::RobotModel<6>::axes);
  print_pose("位姿", pose);

  // ============================================================
  // 3. 逆解：位姿 → 关节角
  //    form = 0 自动选解（默认 PREFER_FORM：优先沿用参考 form；无同支解或同支距离 > 0.25 rad
  //    时改取更近候选，并返回 BRANCH_SWITCHED）；实时场景传上一周期关节角以保持连续
  // ============================================================
  tl::RobotModel<6>::Joints solved{};
  tl::KinematicsStatus status = kin6.ik(pose, solved, joints);
  if (!is_ok(status))
  {
    std::cerr << "[ERROR] 逆解失败: status=" << static_cast<int>(status) << std::endl;
    return -1;
  }
  std::cout << "\n[逆解] 位姿 → 关节角（参考点 = 上一周期关节角，form=0 自动选解）" << std::endl;
  print_joints("解出的关节角 (deg)", solved.data(), tl::RobotModel<6>::axes);

  // 以关节角零位为参考点：ref_joints 无默认值，须显式传入（离线一次性求解可这样给）
  tl::RobotModel<6>::Joints zero_joints{};
  status = kin6.ik(pose, solved, zero_joints);
  std::cout << "  零位参考点: status=" << static_cast<int>(status) << std::endl;

  // ============================================================
  // 4. form 分支枚举（仅标准球腕 6 轴支持；编号与控制器 configuration 一致）
  //    8 个分支各自满足目标位姿，调用方按需要挑一个（如避障、保持构型）
  //    6 轴无冗余自由度 → 无臂角概念：此类机型上 kin6.arm_angle_of(...) 返回 PARAM_ERR（本示例不演示）
  // ============================================================
  std::cout << "\n[分支枚举] 8 个构型分支（同一目标位姿）" << std::endl;
  for (int form = 1; form <= 8; ++form)
  {
    tl::IKOptions opts;
    opts.form = form;
    status = kin6.ik(pose, solved, joints, opts);
    std::cout << "  form=" << form << " status=" << static_cast<int>(status);
    if (is_ok(status))
    {
      std::cout << " J1=" << std::fixed << std::setprecision(2) << solved[0] << " J3=" << solved[2]
                << " J5=" << solved[4];
    }
    std::cout << std::endl;
  }

  // ============================================================
  // 5. 7 轴机型（S-R-S 构型）：连杆数组 + 关节限位
  //    轴数在编译期固定：链路数必须与实例一致（写错长度在 Python 侧抛 TypeError、
  //    C++ 侧编译期即不通过），故不存在运行期的「轴数不符」分支
  // ============================================================
  tl::RobotModel<7>::Links links7 = {
      tl::DHLink{0.0, -90.0, 263.0, 0.0}, tl::DHLink{0.0, 90.0, 0.0, 0.0},
      tl::DHLink{0.0, -90.0, 320.5, 0.0}, tl::DHLink{0.0, -90.0, 0.0, -90.0},
      tl::DHLink{0.0, 90.0, 279.5, 0.0},  tl::DHLink{0.0, -90.0, 0.0, 90.0},
      tl::DHLink{0.0, 0.0, 161.5, 0.0}};
  // 逐轴关节限位（取自控制器关节参数；J4 / J6 为 [-245, 65] 的非对称区间）
  constexpr std::array<std::array<double, 2>, tl::RobotModel<7>::axes> kLimits7 = {
      {{-179.0, 179.0},
       {-135.0, 135.0},
       {-179.0, 179.0},
       {-245.0, 65.0},
       {-179.0, 179.0},
       {-245.0, 65.0},
       {-179.0, 179.0}}};
  tl::RobotModel<7>::Limits limits{};
  for (std::size_t i = 0; i < limits.size(); ++i)
  {
    limits[i].min = kLimits7[i][0];
    limits[i].max = kLimits7[i][1];
  }
  tl::RobotModel<7> kin7(links7, limits);
  std::cout << "\n[7 轴] 轴数=" << tl::RobotModel<7>::axes << "，模型合法=" << kin7.is_valid()
            << "，校验限位=" << kin7.has_limits() << std::endl;

  tl::RobotModel<7>::Joints joints7 = {30.0, 60.0, -30.0, 20.0, 40.0, 50.0, 10.0};
  tl::RobotModel<7>::Poses pose7{};
  if (kin7.fk(joints7, pose7) != tl::KinematicsStatus::OK)
  {
    std::cerr << "[ERROR] 7 轴正解失败" << std::endl;
    return -1;
  }
  tl::RobotModel<7>::Joints solved7{};
  status = kin7.ik(pose7, solved7, joints7);
  std::cout << "[7 轴逆解] status=" << static_cast<int>(status) << std::endl;
  print_joints("解出的关节角 (deg)", solved7.data(), tl::RobotModel<7>::axes);

  // ============================================================
  // 5.1 臂角 ψ（仅 7 轴）：关节角 → ψ，以及固定 ψ 逆解
  //     ψ 是冗余自由度的参数（单位 rad，取值域 [-π, π)，π 与 -π 等价）：ψ = 0 表示上臂落在「肩心-
  //     腕心连线 û 与基座 z 轴张成的平面」内、朝 +z 一侧（肘部抬起）；ψ > 0 表示绕 û 按右手方向
  //     （从肩心看向腕心）旋转；任意 2π 等价表示合法。ψ 无定义（û ∥ z、肘全伸/全折）时返回
  //     NO_SOLUTION 且不改写出参。6 轴无冗余自由度 → 返回 PARAM_ERR（本示例不演示）。
  // ============================================================
  double psi = 0.0;
  status = kin7.arm_angle_of(joints7, psi);
  if (status != tl::KinematicsStatus::OK)
  {
    std::cerr << "[ERROR] 臂角反查失败: status=" << static_cast<int>(status) << std::endl;
    return -1;
  }
  std::cout << "\n[臂角] 关节角 → ψ: status=" << static_cast<int>(status) << " ψ=" << std::fixed
            << std::setprecision(6) << psi << " rad（" << tl::rad2deg(psi) << " deg）" << std::endl;

  // 固定臂角逆解：IKOptions::arm_angle_rad 给数值即按该 ψ 求解（硬约束）
  tl::IKOptions psi_opts;
  psi_opts.arm_angle_rad = psi;
  status = kin7.ik(pose7, solved7, joints7, psi_opts);
  if (!is_ok(status))
  {
    std::cerr << "[ERROR] 固定臂角逆解失败: status=" << static_cast<int>(status) << std::endl;
    return -1;
  }
  std::cout << "[固定臂角逆解] status=" << static_cast<int>(status) << std::endl;
  print_joints("解出的关节角 (deg)", solved7.data(), tl::RobotModel<7>::axes);
  // 反查解出的臂角：应与请求值一致（arm_angle_of 是 ψ 定义的唯一权威实现）
  double psi_check = 0.0;
  const tl::KinematicsStatus psi_check_status = kin7.arm_angle_of(solved7, psi_check);
  // 反查失败或反查值与请求值不符都属自洽性缺陷：示例兼作冒烟，直接以非 0 退出码报出
  if (psi_check_status != tl::KinematicsStatus::OK)
  {
    std::cerr << "[ERROR] 解出关节角的臂角反查失败: status=" << static_cast<int>(psi_check_status)
              << std::endl;
    return -1;
  }
  if (std::fabs(std::remainder(psi_check - psi, 2.0 * M_PI)) > 1e-6)
  {
    std::cerr << "[ERROR] 固定臂角解自洽失败: 反查 ψ=" << psi_check << " ≠ 请求 ψ=" << psi << std::endl;
    return -1;
  }
  std::cout << "  反查 ψ=" << std::fixed << std::setprecision(6) << psi_check << " rad（请求 ψ=" << psi
            << " rad）" << std::endl;

  // 固定 ψ 后解为 ≤8 个离散分支，与 8 个 form 一一对应；逐个枚举看哪些 form 有解。
  // 注意：7 轴 form 为本库定义的位序，不保证与控制器 configuration 一致，不可回传到指令配置
  std::cout << "\n[固定臂角 + form 枚举] 同一 ψ 下的离散分支" << std::endl;
  for (int form = 1; form <= 8; ++form)
  {
    tl::IKOptions opts;
    opts.form = form;
    opts.arm_angle_rad = psi;
    status = kin7.ik(pose7, solved7, joints7, opts);
    std::cout << "  form=" << form << " status=" << static_cast<int>(status);
    if (is_ok(status))
    {
      double form_psi = 0.0;
      const tl::KinematicsStatus psi_status = kin7.arm_angle_of(solved7, form_psi);
      if (psi_status == tl::KinematicsStatus::OK &&
          std::fabs(std::remainder(form_psi - psi, 2.0 * M_PI)) > 1e-6)
      {
        std::cerr << "[ERROR] form=" << form << " 解自洽失败: 反查 ψ=" << form_psi
                  << " ≠ 请求 ψ=" << psi << std::endl;
        return -1;
      }
      std::cout << " J=[";
      for (int i = 0; i < tl::RobotModel<7>::axes; ++i)
      {
        std::cout << (i == 0 ? "" : " ") << std::fixed << std::setprecision(1) << solved7[i];
      }
      std::cout << "] ψ反查=";
      if (psi_status == tl::KinematicsStatus::OK)
      {
        std::cout << std::setprecision(6) << form_psi << " rad";
      }
      else
      {
        std::cout << "无定义";
      }
    }
    std::cout << std::endl;
  }
  // 恢复数值格式（后续段落沿用 print_joints 设定的 fixed / 4 位）
  std::cout << std::fixed << std::setprecision(4);

  // ============================================================
  // 5.2 便捷入口：全解枚举 / 臂角可行区间 / 臂角采样
  //     三者出参为 std::vector，条数随位姿与限位而变（不是定长），故接口不标 noexcept
  //     （可先 reserve 规避分配：全解 ≤ kMaxBranches 支）
  // ============================================================
  std::vector<tl::IKSolution> sols;
  sols.reserve(static_cast<std::size_t>(tl::kMaxBranches));
  status = kin7.ik_all(pose7, sols, psi); // ψ 为第 3 个实参（7 轴不给 ψ 返回 PARAM_ERR）
  if (!is_ok(status))
  {
    std::cerr << "[ERROR] ik_all 失败: " << static_cast<int>(status) << std::endl;
    return -1;
  }
  std::cout << "\n[全解] ik_all: status=" << static_cast<int>(status)
            << " 支数=" << sols.size() << std::endl;
  for (const tl::IKSolution& s : sols)
  {
    std::cout << "  form=" << s.form << " J=[";
    for (int i = 0; i < tl::RobotModel<7>::axes; ++i)
    {
      std::cout << (i == 0 ? "" : " ") << std::fixed << std::setprecision(1) << s.q[i];
    }
    std::cout << "] ψ=" << std::setprecision(6) << s.arm_angle_rad
              << " status=" << static_cast<int>(s.status)
              << " 越限关节=" << s.limit_joint << std::endl;
  }

  // arm_angle_ranges：每个 form 在 ψ 上的可行闭区间（避障 / 避开限位主入口；同 form 可有多段）
  std::vector<tl::ArmAngleRange> ranges;
  status = kin7.arm_angle_ranges(pose7, ranges);
  if (!is_ok(status))
  {
    std::cerr << "[ERROR] arm_angle_ranges 失败: " << static_cast<int>(status) << std::endl;
    return -1;
  }
  std::cout << "[臂角可行区间] 段数合计=" << ranges.size() << std::endl;
  const std::size_t range_show = ranges.size() < 12 ? ranges.size() : 12;
  for (std::size_t i = 0; i < range_show; ++i)
  {
    const tl::ArmAngleRange& r = ranges[i];
    std::cout << std::fixed << std::setprecision(4) << "  form=" << r.form << " ψ∈[" << r.lo
              << ", " << r.hi << "] rad 端点原因 lo=" << bound_name(r.lo_reason)
              << " hi=" << bound_name(r.hi_reason) << " 绑定关节 lo=" << r.lo_joint
              << " hi=" << r.hi_joint << std::endl;
  }
  if (ranges.size() > range_show)
  {
    std::cout << "  ...（共 " << ranges.size() << " 条，示例仅打印前 " << range_show << " 条）"
              << std::endl;
  }

  // ik_arm_angle_samples：在 ψ 区间上按步长采样求支（离散采样、非全集；全周即 lo=-π, hi=π）
  std::vector<tl::IKSolution> samples;
  status = kin7.ik_arm_angle_samples(pose7, samples, -M_PI, M_PI, 0.5);
  if (!is_ok(status))
  {
    std::cerr << "[ERROR] ik_arm_angle_samples 失败: " << static_cast<int>(status)
              << std::endl;
    return -1;
  }
  std::cout << "[臂角采样] 全周 step=0.5 rad: 条数=" << samples.size()
            << "（每采样点 ≤" << tl::kMaxBranches << " 支）" << std::endl;

  // 恢复数值格式（后续段落沿用 print_joints 设定的 fixed / 4 位）
  std::cout << std::fixed << std::setprecision(4);

  // ============================================================
  // 6. 失败语义：目标不可达 → status=UNREACHABLE，出参不被改写
  //    返回值只有 status 一个通道：OK / SINGULAR_WRIST 等成功状态，其余为失败原因，PARAM_ERR 为入参非法
  // ============================================================
  tl::RobotModel<7>::Poses far_pose{};
  far_pose[0] = 3000.0; // 远超工作空间
  tl::RobotModel<7>::Joints untouched = {1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0};
  status = kin7.ik(far_pose, untouched, joints7);
  std::cout << "\n[失败语义] 不可达目标: status=" << static_cast<int>(status)
            << "（出参保持原值 J1=" << untouched[0] << "）" << std::endl;
  return 0;
}
