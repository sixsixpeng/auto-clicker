@echo off
pyinstaller -F -w --uac-admin -i m8.ico GUI_main.py keyboard_package.py mouse_package.py tool_method.py GUI_log.py
pause