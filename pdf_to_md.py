"""
PDF 转 Markdown 工具
使用方法：
1. 把此脚本放到 PDF 文件旁边
2. 运行: python pdf_to_md.py
3. 会生成同名 .md 文件
"""

import os
from pypdf import PdfReader

# PDF 文件名（修改这里）
PDF_FILE = "Offer帮 Resume Verb List.pdf"

# 输出 Markdown 文件名
MD_FILE = PDF_FILE.replace(".pdf", ".md")

def convert():
    if not os.path.exists(PDF_FILE):
        print(f"找不到文件: {PDF_FILE}")
        return

    reader = PdfReader(PDF_FILE)
    text = ""

    for i, page in enumerate(reader.pages):
        print(f"正在处理第 {i+1} 页...")
        text += page.extract_text() + "\n\n"

    with open(MD_FILE, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"完成！已保存为: {MD_FILE}")

if __name__ == "__main__":
    convert()
