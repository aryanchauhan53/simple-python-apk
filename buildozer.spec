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

# --- Key fixes ---
p4a.branch = develop
android.api = 36
android.ndk = 29

# Tell Buildozer to use the pre-installed system SDK
android.sdk_path = /usr/local/lib/android/sdk

# Let Buildozer handle updates, but now it will use the correct SDK
# android.skip_update = True  <-- REMOVE this line

android.build_tools_version = 35.0.0
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
