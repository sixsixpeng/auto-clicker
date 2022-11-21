# coding = utf-8
# File date: Hi_2022/11/7 22:46
# File_name: GUI_main.py
from mouse_package import mouse_method
from keyboard_package import keyboard_method
from tool_method import *
from tkinter import Tk, Frame, Label, Button as tk_Button
from tkinter.ttk import Notebook
from tkinter.scrolledtext import ScrolledText
from pynput.mouse import Button
from pynput.keyboard import Key
import pynput
from threading import Thread
import time

left_bt = Button.left
ctrl_key = Key.ctrl

# 键盘按下时间
global last_events_time


class RecorClicker(mouse_method, keyboard_method):
    def __init__(self, master):
        super().__init__()
        # 创建record目录
        if not os.path.exists("./record"):
            os.mkdir("./record")

        self.root = master

        # 录制状态、播放状态
        self.record_status = False
        self.play_status = False

        # 初始化界面
        self.notebook = Notebook(self.root)  # 创建Notebook
        self.record_frame = Frame(self.notebook)  # 创建Frame1
        self.play_frame = Frame(self.notebook)  # 创建Frame2

        self.notebook.add(self.record_frame, text=f"{' ' * 17}录 制{' ' * 17}")  # 创建选项卡1同时插入Frame1
        self.notebook.add(self.play_frame, text=f"{' ' * 17}回 放{' ' * 17}")  # 创建选项卡2同时插入Frame2
        self.notebook.place(relx=0.005, rely=0, relwidth=0.995, relheight=1)

        # 两个界面布局初始化
        self.gui_layout()

        # 窗口关闭回调
        self.root.protocol('WM_DELETE_WINDOW', self.root_close)

        # 主循环
        self.root.mainloop()

    def gui_layout(self):
        """
        两个界面布局初始化
        """
        # ----------------------------------录像界面----------------------------------
        # 录像界面按钮和多行文本框
        record_label = Label(self.record_frame, text="", bg="FloralWhite", anchor="w")
        record_start = tk_Button(self.record_frame, text="开始/停止[F12]", bg="Lime")
        record_scrolledtext = ScrolledText(self.record_frame)

        # 按钮方法绑定
        record_start.config(command=lambda: self.record_start(record_label, record_scrolledtext))

        # 录像界面布局
        record_start.place(relx=0.25, rely=0.013, relwidth=0.5, relheight=0.07)
        record_label.place(relx=0, rely=0.09, relwidth=0.99, relheight=0.07)
        record_scrolledtext.place(relx=0, rely=0.17, relwidth=0.99, relheight=0.832)

        # ----------------------------------回放界面----------------------------------
        # 回放界面按钮和多行文本狂
        play_label = Label(self.play_frame, text="", bg="FloralWhite", anchor="w")
        play_start = tk_Button(self.play_frame, text="开始/停止[F10]", bg="Lime")
        play_save = tk_Button(self.play_frame, text="保存", bg="Thistle")
        play_open = tk_Button(self.play_frame, text="打开", bg="OldLace")
        play_scrolledtext = ScrolledText(self.play_frame)

        # 按钮方法绑定
        play_start.config(command=lambda: self.play_start(play_label, play_scrolledtext))
        play_open.config(command=lambda: write_to_text(play_label, play_scrolledtext))
        play_save.config(command=lambda: write_to_txt(play_label, play_scrolledtext))

        # 回放界面布局
        play_start.place(relx=0.1, rely=0.013, relwidth=0.28, relheight=0.07)
        play_save.place(relx=0.48, rely=0.013, relwidth=0.15, relheight=0.07)
        play_open.place(relx=0.73, rely=0.013, relwidth=0.15, relheight=0.07)
        play_label.place(relx=0, rely=0.09, relwidth=0.99, relheight=0.07)
        play_scrolledtext.place(relx=0, rely=0.17, relwidth=0.99, relheight=0.832)

        # ----------------------------------键盘监控----------------------------------
        # 开启键盘监控,键盘进程长留。守护主进程
        args = (record_label, record_scrolledtext, play_label, play_scrolledtext)
        listener_keyboard_thread = Thread(target=self.keyboard_listener, args=args)
        listener_keyboard_thread.setDaemon(True)
        listener_keyboard_thread.start()

    def record_start(self, record_label: Label, record_scrolled_text: ScrolledText):
        """
        :param record_label: 需要显示保存路径的label
        :param record_scrolled_text: 多行文本框
        :return: 无返回,开始/停止录制
        """
        # 检测是否处于播放界面
        if self.notebook.select() == ".!notebook.!frame2":
            messagebox.showwarning(title="当前处于回放界面", message="当前处于回放界面，请先切换到录制界面。")
            print(f"{'-' * 20}当前处于回放界面，请先切换到录制界面{'-' * 20}")
            return

        # 当录制状态为False时,开启录制
        if not self.record_status:  # 检测是否处于播放模式
            # 防止反复开始录制先清空text
            record_scrolled_text.delete(0.0, END)

            # 更新录制状态
            self.record_status = True
            self.play_status = False

            # 创建录像文件
            print(f"{'-' * 20}1秒后开始运行监控鼠标和键盘动作{'-' * 20}")
            time.sleep(1)
            creat_record_file(record_label)

            # 开始记录上一次操作时间
            global last_events_time
            last_events_time = get_time()

            # 单独进程,监控鼠标
            mouse_listener_thread = Thread(target=self.mouse_listener, args=(record_scrolled_text,))
            mouse_listener_thread.setDaemon(True)
            mouse_listener_thread.start()

        # 当录制状态为True时,结束录制
        elif self.record_status:
            self.record_status = False

            # 结束自动保存录像
            write_to_txt(record_label, record_scrolled_text)
            print(f"{'-' * 20}录制停止,更新record_status为False,在点点试试看{'-' * 20}")

    def play_start(self, play_label, play_scrolledtext):
        """
        开始停止播放点击回调
        """
        # 检测是否处于播放界面
        if self.notebook.select() == ".!notebook.!frame":
            messagebox.showwarning(title="当前处于录制界面", message="当前处于录制界面，请先切换到回放界面")
            print(f"{'-' * 20}当前处于录制界面，请先切换到回放界面{'-' * 20}")
            return

        # 检测是否已经打开录像文件
        if not play_label["text"]:
            messagebox.showwarning("未打开文件", "请先打开需要播放的录像文件")
            print(f"{'-' * 20}请先打开需要播放的录像文件{'-' * 20}")
            return

        # 检测当前是否处于录制模式
        if not self.play_status:  # 开始播放
            if self.record_status:  # 检测是否处于播放模式
                messagebox.showwarning(title="当前处于录制模式", message="当前处于录制模式，请先按下F12结束录制。")
                return
            self.play_status = True

            # 独立进程中进行播放
            play_video_thred = Thread(target=self.play_video, args=(play_scrolledtext,))
            play_video_thred.setDaemon(True)
            play_video_thred.start()

        elif self.play_status:  # 停止播放
            self.play_status = False
            print(f"{'-' * 20}播放已经强制停止{'-' * 20}")

    def mouse_listener(self, scrolled_text: ScrolledText):
        """鼠标监听"""

        def on_move(x, y):
            """
            :param x: 点击时的x坐标, 绝对坐标。int类型
            :param y: 点击时的y坐标,绝对坐标。int类型
            :return: 鼠标发生移动时触发
            """
            # 检测录制状态停止监控
            if not self.record_status:
                return False

            # 把鼠标移动事件转换成字符串插入滚动文本框
            global last_events_time
            self.write_mouse_move(scrolled_text, x, y, get_sleep_time(last_events_time))
            # 记录本次操作结束时间，计算下个动作的间隔时间
            last_events_time = get_time()

        def on_click(x, y, button, pressed):
            """
            :param x: 点击时的x坐标, 绝对坐标。int类型
            :param y: 点击时的y坐标,绝对坐标。int类型
            :param button: 鼠标点击的按键。pynput.mouse.Button类型
            :param pressed: 布尔类型,Ture代表按钮下,False代表释放按键
            :return: 点击时间触发该方法
            """
            # 检测录制状态停止监控
            if not self.record_status:
                return False

            global last_events_time
            if pressed:
                # 把鼠标按下转换成字符串插入滚动文本框
                self.write_mouse_press(scrolled_text, f"{button}", get_sleep_time(last_events_time))
                # 记录本次操作结束时间，计算下个动作的间隔时间
                last_events_time = get_time()
                print(f"{'-' * 20}在坐标({x}, {y})按下{button}已记录{'-' * 20}")

            elif not pressed:
                # 把鼠标松开转换成字符串插入滚动文本框
                self.write_mouse_release(scrolled_text, f"{button}", get_sleep_time(last_events_time))
                # 记录本次操作结束时间，计算下个动作的间隔时间
                last_events_time = get_time()
                print(f"{'-' * 20}在坐标({x}, {y})释放{button}已记录{'-' * 20}")

        def on_scroll(x, y, dx, dy):
            """
            :param x: 点击时的x坐标, 绝对坐标。int类型
            :param y: 点击时的y坐标,, 绝对坐标。int类型
            :param dx: 同dy 应该是左右滚动。int类型
            :param dy: 1向上,-1向下滚动。int类型
            :return: 鼠标滚动时触发该方法
            """
            if x or y:
                pass

            # 检测录制状态停止监控
            if not self.record_status:
                return False

            # 把鼠标滚动事件转换成字符串插入滚动文本框
            global last_events_time
            self.write_mouse_scroll(scrolled_text, dx, dy, get_sleep_time(last_events_time))
            # 记录本次操作结束时间，计算下个动作的间隔时间
            last_events_time = get_time()

        # 持续监控鼠标
        with pynput.mouse.Listener(on_move=on_move, on_click=on_click, on_scroll=on_scroll) as listener:
            listener.join()

    def keyboard_listener(self, record_label, record_scrolledtext, play_label, play_scrolledtext):
        """键盘监听"""

        def on_press(key):
            """
            :param key: 按下的按键。pynput.keyboard.Key
            :return: 按下按键时调用该方法
            """
            if not self.record_status:  # 如果录制未开启忽略所有按下
                print(f"{'-' * 20}未开启录制不记录按下按键{key}{'-' * 20}")

            elif self.record_status:  # 如果录制状态开启
                if key == Key.f12 or key == Key.f10:  # 如果按下的是f10或f12则忽略
                    print(f"{'-' * 20}此时录制状态：{self.record_status}，按下{key}忽略不记录{'-' * 20}")

                else:
                    # 把键盘按下事件写入滚动文本框
                    global last_events_time
                    self.write_key_press(record_scrolledtext, f"{key}", get_sleep_time(last_events_time))
                    # 记录本次操作结束时间，计算下个动作的间隔时间
                    last_events_time = get_time()
                    print(f"{'-' * 20}此时录制状态：{self.record_status}，按下：{key}{'-' * 20}")

        def on_release(key):
            """
            :param key: 按下的按键。pynput.keyboard.Key
            :return: 松开按键时回调该方法
            """
            # 检测按键
            if key == pynput.keyboard.Key.f12:  # 释放F12时
                if not self.record_status:  # 释放F12开始录制
                    # 这里不改状态 调用record_start修改了
                    print(f"{'-' * 20}检测到释放F12,尝试开始录制,并停止播放{'-' * 20}")
                    self.record_start(record_label, record_scrolledtext)

                elif self.record_status:  # 释放F12停止录制
                    print(f"{'-' * 20}检测到释放F12,停止录制{'-' * 20}")
                    self.record_start(record_label, record_scrolledtext)

            elif key == pynput.keyboard.Key.f10:  # 释放F10时
                if not self.play_status:  # 释放F10开始播放
                    print(f"{'-' * 20}检测到释放F10,尝试开始播放,并停止录像{'-' * 20}")
                    self.play_start(play_label, play_scrolledtext)

                elif self.play_status:  # 释放F10停止播放
                    print(f"{'-' * 20}检测到释放F10, 停止播放{'-' * 20}")
                    self.play_start(play_label, play_scrolledtext)

                else:
                    print(f"{'-' * 20}键盘监控,释放F10后遇到未知错误{'-' * 20}")

            elif not self.record_status:  # 如果录制状态未开启，则忽略
                print(f"{'-' * 20}录制已关闭，不记录释放按键{key}{'-' * 20}")
            else:  # 当释放其他按键时,写入
                # 把键盘释放事件写入滚动文本框
                global last_events_time
                self.write_key_release(record_scrolledtext, f"{key}", get_sleep_time(last_events_time))
                # 记录本次操作结束时间，计算下个动作的间隔时间
                last_events_time = get_time()
                print(f"{'-' * 20}此时录制状态：{self.record_status}，释放：{key}{'-' * 20}")

        # 注册系统全局热键监控键盘,监控按下F10
        with pynput.keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
            listener.join()

    def play_video(self, play_scrolledtext: ScrolledText):
        """
        :param play_scrolledtext: 要播放录像的滚动文本框
        :return: 1秒后自动进行播放
        """
        print(f"{'-' * 20}1秒后开始播放录像{'-' * 20}")
        time.sleep(1)

        # 提取出所有字符串
        all_str = play_scrolledtext.get(0.0, END).splitlines()
        # 提取出文本行数
        all_lines = len(all_str)
        print(f"all_lines：{all_lines}\n\n")

        # 遍历每行并执行
        for line_num, line in zip(range(all_lines), all_str):
            if not self.play_status:  # 强制停止
                print(f"{'-' * 20}强制结束回放{'-' * 20}")
                break
            if line == "":  # 遇到空行跳过
                print(f"{'-' * 20}第{line_num + 1}行为空行跳过执行{'-' * 20}")
                continue
            else:
                # 给每一行补上self.
                line = f"self.{line}"

            # 给执行的内容添加tag标记，标红加下划线
            line_lenth = len(line)  # 执行行长度
            line_index1 = f"{line_num}.0"  # 标记tag起始位置
            line_index2 = f"{line_num}.{line_lenth}"  # 标记tag结束位置
            play_scrolledtext.tag_add("in_progress", line_index1, line_index2)  # 设置tag
            play_scrolledtext.tag_config("in_progress", foreground="red", underline=True)

            # 设置标记，当到最底部时，每次下移一行
            play_scrolledtext.mark_set("in_progress_mark", f"{line_num + 1}.0")  # 设置标记
            play_scrolledtext.see("in_progress_mark")  # 移动光标到标记

            # 设置标记，当到最底部时，每次下移多行
            # if line_num % 20 == 0:
            #     play_scrolledtext.mark_set("in_progress_mark", f"{line_num + 27}.0")  # 设置标记
            #     play_scrolledtext.see("in_progress_mark")  # 移动光标到标记

            # 执行
            print(f"准备执行内容:{line}")
            try:
                eval(line)
            except:
                messagebox.showerror(title="录像文件损坏", message=f"回放文件内容被篡改，回放到第{line_num + 1}行发现错误，无法继续，已结束回放。")
                self.play_status = False
                print(f"回放文件内容被篡改，回放到第{line_num + 1}行发现错误，无法继续，已结束回放")
                return

            play_scrolledtext.tag_delete("in_progress")  # 执行完成删除tag

            play_scrolledtext.mark_unset("in_progress_mark")  # 下移一行，删除标记

            # 下移多行，删除标记方法
            # if line_num % 20 == 0:
            #     play_scrolledtext.mark_unset("in_progress_mark")  # 执行完成删除标记

        # 执行完成回放状态改回False
        print(f"{'-' * 20}执行完成{'-' * 20}\n\n")
        self.play_status = False

    def root_close(self):
        """关闭回调"""
        # 更新状态
        self.record_status = False
        self.play_status = False

        # 关闭窗口，杀死所有子组件
        self.root.destroy()


if __name__ == '__main__':
    # 主窗口
    root = Tk()

    # 窗口标题
    root.title("Auto Clicker")

    # 桌面长宽
    win_w = root.winfo_screenwidth()
    win_h = root.winfo_screenheight()

    # 窗口长宽
    width = 350
    height = 450

    # 设置窗口位置和长宽
    root.geometry(f"{width}x{height}+{(win_w - width) // 2}+{(win_h - height) // 2}")
    root.resizable(False, False)  # 不可调整大小

    # 窗口置顶
    # root.wm_attributes('-topmost', 1)

    RecorClicker(root)
