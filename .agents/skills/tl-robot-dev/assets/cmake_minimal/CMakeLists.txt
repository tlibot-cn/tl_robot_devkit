# TL SDK 最小 C++ 工程（技能包模板）
#
# 用法：
#   cmake -S . -B build -DTL_SDK_INCLUDE=<devkit>/01-上位机/v3.2.0（当前）/01-头文件/include \
#                      -DTL_SDK_LIB=<devkit>/01-上位机/v3.2.0（当前）/02-库文件/linux-x86
#   cmake --build build
cmake_minimum_required(VERSION 3.16)
project(tl_minimal LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# MSVC /utf-8：SDK 头文件是 UTF-8 且含大量中文注释，
# 缺此选项时 zh-CN(cp936) 下会刷 C4819（开 /WX 则直接失败）
add_compile_options($<$<CXX_COMPILER_ID:MSVC>:/utf-8>)

if(NOT TL_SDK_INCLUDE OR NOT TL_SDK_LIB)
  message(FATAL_ERROR "请传 -DTL_SDK_INCLUDE=<...>/01-头文件/include -DTL_SDK_LIB=<...>/02-库文件/<平台>")
endif()

add_executable(tl_minimal main.cpp)
target_include_directories(tl_minimal PRIVATE "${TL_SDK_INCLUDE}")
target_link_directories(tl_minimal PRIVATE "${TL_SDK_LIB}")
target_link_libraries(tl_minimal PRIVATE tl_host)

# 让可执行文件在构建树里就能找到 libtl_host.so
if(UNIX)
  set_target_properties(tl_minimal PROPERTIES
    BUILD_RPATH "${TL_SDK_LIB}"
    INSTALL_RPATH "${TL_SDK_LIB}")
endif()
