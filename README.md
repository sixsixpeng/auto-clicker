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
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ "pynput<1.7.0"
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ pyinstaller
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ loguru
pyinstaller -F -w --uac-admin -i m8.ico -n "Auto Clicker" GUI_main.py keyboard_package.py mouse_package.py tool_method.py GUI_log.py
```

```
# 其他备用可选镜像
http://pypi.doubanio.com/simple/
https://pypi.tuna.tsinghua.edu.cn/simple/
https://mirrors.ustc.edu.cn/pypi/web/simple/
https://mirrors.aliyun.com/pypi/simple/
https://mirrors.163.com/pypi/simple/
https://mirrors.cloud.tencent.com/pypi/simple/
https://mirrors.huaweicloud.com/repository/pypi/simple
https://mirrors.bfsu.edu.cn/pypi/web/pypi/
http://mirrors.hit.edu.cn/pypi/web/simple/
```

#### 使用说明

自己看，界面就那几个按钮

#### 截图
![输入图片说明](%E5%BD%95%E5%83%8F%E7%95%8C%E9%9D%A2%E6%88%AA%E5%9B%BE--%E5%8A%A0%E8%BD%A8%E8%BF%B9%E5%8B%BE%E9%80%89%E7%89%88%E6%9C%ACimage.png)
![输入图片说明](%E5%9B%9E%E6%94%BE%E7%95%8C%E9%9D%A2.png)
