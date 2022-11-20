# coding = utf-8
# File date: Hi_2022/11/7 22:46
# File_name: recordingPlayback.py
"""鼠标动作工具库，直接实现点击 移动 滚动的操作"""
from tkinter import END
from tkinter.scrolledtext import ScrolledText
import pynput
from pynput.mouse import Button


class mouse_method:
    """鼠标实例化"""

    def __init__(self):
        # 鼠标
        super().__init__()
        self.mouse = pynput.mouse.Controller()

    def mouse_move(self, x, y):
        """
        :param x: x坐标，相对屏幕的绝对值
        :param y: Y坐标，相对屏幕的绝对值
        :return: 鼠标在规定时间移动到指定点
        """
        self.mouse.position = (x, y)

    @staticmethod
    def write_mouse_move(text: ScrolledText, x, y):
        """
        :param text: 需要写入的滚动文本框
        :param x: x坐标，相对屏幕的绝对值
        :param y: Y坐标，相对屏幕的绝对值
        :return: 向滚动文本框最后写入调用mouse_move方法的字符串
        """
        text.insert(END, f"self.mouse_move({x}, {y})\n")

    def mouse_press(self, mouse_button: Button):
        """
        :param mouse_button: 需要按下的按键字符串需要转换成如self.mouse_left
        :return: 按下指定按键，但不会释放
        """
        self.mouse.press(mouse_button)

    @staticmethod
    def write_mouse_press(text: ScrolledText, mouse_button: str):
        """
        :param text: 需要写入的滚动文本框
        :param mouse_button: 需要按下的按键字符串需要转换成如self.mouse_left
        :return: 向滚动文本框最后写入调用mouse_press方法的的字符串
        """
        text.insert(END, f"self.mouse_press({mouse_button})\n")

    def mouse_release(self, mouse_button: Button):
        """
        :param mouse_button: 需要松开的键位
        :return: 按下指定按键，但不会释放
        """
        self.mouse.release(mouse_button)

    @staticmethod
    def write_mouse_release(text: ScrolledText, mouse_button: str):
        """
        :param text: 需要写入的滚动文本框
        :param mouse_button: 需要松开的按键字符串需要转换成如self.mouse_left
        :return: 向滚动文本框最后写入调用mouse_release方法的的字符串
        """
        text.insert(END, f"self.mouse_release({mouse_button})\n")

    def mouse_scroll(self, x, y):
        """
        :param x:
        :param y: y为负数向上，正数向下
        :return: 滚动鼠标滚轮
        """
        self.mouse.scroll(x, y)

    @staticmethod
    def write_mouse_scroll(text: ScrolledText, dx, dy):
        """
        :param text: 需要写入的滚动文本框
        :param dx:
        :param dy: dy为负数向上，正数向下
        :return: 滚动鼠标滚轮
        :return: 向滚动文本框最后写入调用mouse_scroll方法的的字符串
        """
        text.insert(END, f"self.mouse_scroll({dx}, {dy})\n")
