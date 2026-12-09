# PythonCode

存放 Python 练习代码的目录，和 `D:\JavaCode` 同级。

## 环境信息

| 项目 | 值 |
| --- | --- |
| Python 版本 | 3.13.17 |
| 虚拟环境 | `D:\PythonCode\.venv`（已创建，VS Code 打开本文件夹会自动使用） |
| 解释器路径 | `D:\PythonCode\.venv\Scripts\python.exe` |
| 格式化 / 检查 | Ruff（保存时自动格式化、自动整理 import） |

## 怎么写、怎么跑

1. 在 VS Code 里打开文件夹 `D:\PythonCode`（文件 → 打开文件夹）。
2. 新建 `xxx.py` 直接写在根目录，和 JavaCode 一样平铺。
3. 运行方式任选：
   - 打开 `.py` 文件按 `F5`（调试，可打断点）
   - 右键 → “在终端中运行 Python 文件”
   - 终端里手动：`python hello.py`

## 装第三方包

虚拟环境已在用，直接装就行，不会污染系统 Python：

```powershell
cd D:\PythonCode
.\.venv\Scripts\Activate.ps1
pip install requests
```

装完 import 即可，VS Code 会自动识别补全。PowerShell 若提示禁止运行脚本，执行一次：

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

或者不激活，直接用解释器装：

```powershell
D:\PythonCode\.venv\Scripts\python.exe -m pip install requests
```

## 文件说明

- `hello.py` —— 最简示例，验证环境是否正常
- `basics.py` —— 常用语法，对照 Java 的写法
