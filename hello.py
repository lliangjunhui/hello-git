# -*- coding: utf-8 -*-
"""第一个上传到 GitHub 的 Python 文件，用来验证提交链路。"""


def greet(name: str) -> str:
    return f"你好，{name}！这是从本机推送到 GitHub 的代码。"


if __name__ == "__main__":
    print(greet("lliangjunhui"))