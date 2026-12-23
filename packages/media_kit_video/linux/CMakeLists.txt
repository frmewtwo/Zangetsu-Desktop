# This file is part of media_kit (https://github.com/media-kit/media-kit).
# Copyright © 2021 & onwards, Hitesh Kumar Saini <saini123hitesh@gmail.com>.
# Use is governed by the MIT license in ../LICENSE.

cmake_minimum_required(VERSION 3.13)
project(media_kit_video LANGUAGES CXX)

set(PLUGIN_NAME "media_kit_video_plugin")
find_package(PkgConfig REQUIRED)
pkg_check_modules(MPV REQUIRED IMPORTED_TARGET mpv>=2.0)
pkg_check_modules(EPOXY REQUIRED IMPORTED_TARGET epoxy)

add_library(${PLUGIN_NAME} SHARED
  "media_kit_video_plugin.cc"
  "texture_gl.cc"
  "texture_sw.cc"
  "video_output_manager.cc"
  "video_output.cc"
  "gl_render_thread.cc"
  "utils.cc"
)
apply_standard_settings(${PLUGIN_NAME})
target_compile_features(${PLUGIN_NAME} PRIVATE cxx_std_17)
set_target_properties(${PLUGIN_NAME} PROPERTIES
  CXX_VISIBILITY_PRESET hidden
  INSTALL_RPATH "$ORIGIN"
)
target_compile_definitions(${PLUGIN_NAME} PRIVATE FLUTTER_PLUGIN_IMPL)
target_include_directories(${PLUGIN_NAME} PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_link_libraries(${PLUGIN_NAME} PRIVATE flutter PkgConfig::GTK PkgConfig::MPV PkgConfig::EPOXY)

find_file(MPV_RUNTIME NAMES libmpv.so.2 PATHS ${MPV_LIBRARY_DIRS} NO_DEFAULT_PATH REQUIRED)
configure_file("${MPV_RUNTIME}" "${CMAKE_CURRENT_BINARY_DIR}/libmpv.so.2" COPYONLY)
set(media_kit_video_bundled_libraries
  "${CMAKE_CURRENT_BINARY_DIR}/libmpv.so.2"
  PARENT_SCOPE
)
