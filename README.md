# 断线重连回放实验 / Document Reconnect Lab

用合成的文档编辑消息验证重连逻辑：只应用连续序号，忽略重复或过期消息，遇到第一个缺号立即停止并返回重放起点。样例不含真实项目代码或文档。只用 Python 标准库。

Windows：解压后进入项目目录，运行 `py -3 -m unittest -v`，再运行 `py -3 reconnect.py demo.json`。
Linux/macOS：运行 `python3 -m unittest -v` 和 `python3 reconnect.py demo.json`。

示例结果：应用 `update paragraph`，最后确认序号为 8，需从序号 9 重放。

The optional dev container config pins Python 3.12 and runs the unit tests on setup. Verified in GitHub Codespaces: all seven unit tests passed, and the CLI demo reported the missing sequence 9.
