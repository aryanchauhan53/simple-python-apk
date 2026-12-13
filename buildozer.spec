[app]
title = MyFirstAPK
package.name = myfirstapk
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# --- Verified fix for build-tools 38.0.0rc1 ---
android.skip_update = True
android.build_tools_version = 35.0.0

[buildozer]
log_level = 2
warn_on_root = 1
