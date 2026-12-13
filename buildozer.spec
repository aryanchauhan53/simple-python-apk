[app]
title = MyFirstAPK
package.name = myfirstapk
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3==3.14.0,kivy
orientation = portrait
fullscreen = 0

# --- Toolchain alignment for Ubuntu 26.04 / p4a develop ---
p4a.branch = develop
android.api = 36
android.ndk = 29
android.sdk_path = /usr/local/lib/android/sdk
android.build_tools_version = 35.0.0
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
