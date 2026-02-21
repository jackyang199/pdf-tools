# PDF 转 Markdown 工具包

> 求职简历资料整理神器 | 小白必备

---

## 📖 这个工具是干什么的？

把 **PDF 文件** 转换成 **Markdown（.md）文件**，方便：
- 复制里面的内容
- 用 Notion/Obsidian 等笔记软件整理
- 用 AI 辅助分析简历写法
- 自己在手机/电脑上看

---

## 🧰 包含文件

```
pdf转换工具/
├── pdf_to_md.py    # PDF 转 Markdown 的核心脚本
└── README.md       # 使用说明（你当前看的这个）
```

---

## 🚀 使用方法（小白教程）

### 第一步：安装 Python

如果你电脑上没有 Python，去这里下载：
👉 https://www.python.org/downloads/

**安装时记得勾选：Add Python to PATH**（很重要！）

### 第二步：安装依赖库

打开 **命令提示符**（Win+R → 输入 cmd → 回车），输入：

```cmd
pip install pypdf
```

然后回车，等安装完成。

### 第三步：准备 PDF 文件

1. 创建一个文件夹，比如叫 `PDF资料`
2. 把要转换的 PDF 放进去
3. 把 `pdf_to_md.py` 也放进去

### 第四步：运行转换

1. 在文件夹空白处，**按住 Shift + 右键**
2. 选择 "在此处打开 PowerShell" 或 "打开终端"
3. 输入：

```cmd
python pdf_to_md.py
```

4. 等待一下，会在同目录生成一个 `.md` 文件

---

## ❓ 常见问题

### Q: 转换出来的文字乱码怎么办？
A: 试试在 PDF 文件名只用英文/数字，不要用中文。

### Q: 转换出来是空白的怎么办？
A: 有些 PDF 是图片做的（扫描件），这种需要用 OCR 工具。这个脚本只能处理文字版 PDF。

### Q: 不会用命令提示符怎么办？
A: 可以在文件夹里新建一个 `.bat` 文件，内容如下：
```batch
pip install pypdf
python pdf_to_md.py
pause
```
双击运行就行。

---

## 📝 脚本核心代码解释（给想学习的人）

```python
from pypdf import PdfReader  # 导入读取 PDF 的工具

reader = PdfReader("文件.pdf")  # 打开 PDF
for page in reader.pages:      # 每一页
    text = page.extract_text()  # 提取文字
    print(text)                 # 打印出来
```

**是不是很简单？** 核心就 3 行！

---

## 🔧 进阶：如何修改脚本？

### 修改输入文件名
找到这行：
```python
PDF_FILE = "Offer帮 Resume Verb List.pdf"
```
把引号里的名字改成你的 PDF 文件名。

### 修改输出文件名
找到这行：
```python
MD_FILE = PDF_FILE.replace(".pdf", ".md")
```
会自动生成同名 .md 文件。

---

## 📚 配套资源

- [pypdf 官方文档](https://pypdf.readthedocs.io/)
- [Python 入门教程](https://www.runoob.com/python3/python3-tutorial.html)

---

## ⚠️ 注意

- 这个工具只能转换**文字版 PDF**（可以直接选中文）
- **扫描版 PDF**（图片）需要用 OCR 工具（如 PDFelement）
- 请尊重版权，这些简历资料仅供个人学习使用

---

## 🤝 贡献

如果发现有 bug 或有新想法，欢迎提交 Issue 或 Pull Request！

---

**祝你求职顺利！** 🎉
