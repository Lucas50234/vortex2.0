[app]
title = VORTEX
package.name = vortex
package.domain = org.vortex
source.dir = .
source.include_exts = py,png,jpg,html,json,js,css
version = 0.1
requirements = python3,kivy==2.3.0,pyjnius,android
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,CAMERA,RECORD_AUDIO,VIBRATE
android.add_src = java
android.archs = arm64-v8a
android.api = 33
android.minapi = 24
android.accept_sdk_license = True
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 0
