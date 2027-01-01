[app]
title = Quant Master
package.name = quantmaster
package.domain = org.quantmaster
source.dir = .
source.include_exts = py
version = 5.8.0
requirements = python3,certifi,openssl,pyjnius,android
orientation = portrait
android.permissions = INTERNET
android.api = 34
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
p4a.bootstrap = webview
p4a.port = 8765

[buildozer]
log_level = 2
