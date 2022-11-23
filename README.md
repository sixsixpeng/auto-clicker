# Auto Clicker

#### 介绍

一个类似于鼠大侠，包含录制和回放鼠标键盘动作的小工具。

#### 安装教程

- 基于python3.7.9 + windows，mac可以自己研究下打包。
- 打包需要安装pyinstaller、pynput、loguru
- 打包命令在已经安装python前提下依次敲入以下命令

```powershell
mkdir test_vent
python -m venv test_vent
.\test_vent\Scripts\activate
pip install -i https://mirrors.aliyun.com/pypi/simple/ "pynput<1.7.0"
pip install -i https://mirrors.aliyun.com/pypi/simple/ pyinstaller
pip install -i https://mirrors.aliyun.com/pypi/simple/ loguru
pyinstaller -F -w --uac-admin -i m8.ico GUI_main.py keyboard_package.py mouse_package.py tool_method.py GUI_log.py
exit
```

#### 使用说明

自己看，界面就那几个按钮

#### 截图

![输入图片说明](%E5%9B%9E%E6%94%BE%E9%A1%B5%E9%9D%A2.png)

![输入图片说明](%E5%BD%95%E5%88%B6%E9%A1%B5%E9%9D%A2.png)
