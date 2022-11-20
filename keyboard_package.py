# coding = utf-8
# File date: Hi_2022/11/15 22:05
# File_name: keyboard_package.py
from pynput.keyboard import Key
import pynput
from tkinter import END
from tkinter.scrolledtext import ScrolledText


class keyboard_method:
    def __init__(self):
        self.keyboard = pynput.keyboard.Controller()

    def keyboard_press(self, key: Key):
        """
        :param key: 要点击的按键
        :return: 无返回，按下指定按键
        """
        self.keyboard.press(key)

    @staticmethod
    def write_key_press(text: ScrolledText, key: str):
        """
        :param text: 需要写入的滚动文本框
        :param key: 需要按下的按键,需要转换成字符串
        :return: 向滚动文本框最后写入调用keyboard_press方法的字符串
        """
        text.insert(END, f"self.keyboard_press({key})\n")

    def keyboard_release(self, key: Key):
        """
        :param key: 要点击的按键
        :return: 无返回，松开指定按键
        """
        self.keyboard.release(key)

    @staticmethod
    def write_key_release(text: ScrolledText, key: str):
        """
        :param text: 需要写入的滚动文本框
        :param key: 需要松开的按键,需要转换成字符串
        :return: 向滚动文本框最后写入调用keyboard_release方法的字符串
        """
        text.insert(END, f"self.keyboard_release({key})\n")
