[app]
# App basic information
title = MyFirstAPK
package.name = myfirstapk
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Key fixes: adapt to Ubuntu 26.04 / GitHub Actions environment
# Force use of p4a develop branch to support new NDK and Python versions
p4a.branch = develop

# Specify stable versions of API and NDK (Ubuntu 26.04 default Python 3.14 requires this)
android.api = 36
android.ndk = 29

# Skip Buildozer's automatic SDK updates to avoid trying to install RC version build-tools
android.skip_update = True

# Explicitly specify stable build-tools version (consistent with the pre-installed version in workflow)
android.build_tools_version = 35.0.0

# Automatically accept SDK licenses to avoid build interruption
android.accept_sdk_license = True

# Optional: specify architecture, keep default or explicitly set arm64
# android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
