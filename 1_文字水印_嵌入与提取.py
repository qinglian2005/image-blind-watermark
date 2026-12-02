# -*- coding: utf-8 -*-
"""
示例 1：文字盲水印 —— 嵌入 + 提取（支持中文，无须原图即可提取）
用法：把下面「配置区」的路径改成你自己的，然后运行本脚本。
"""
from wm_utils import embed_text, extract_text

# ============ 配置区 ============
ORIGIN_IMG = "原图.jpg"          # 原图路径
OUT_IMG = "带水印图.png"          # 嵌入水印后的输出路径
WATERMARK_TEXT = "保密素材-禁止外传-2026"   # 要隐藏的文字
PASSWORD_WM = 123456             # 水印密码（嵌入/提取必须一致，丢了无法提取）
PASSWORD_IMG = 1                 # 图片分块密码（嵌入/提取必须一致）
# ================================

if __name__ == "__main__":
    # 1. 嵌入文字水印，返回水印 bit 长度（提取时要用）
    bit_len = embed_text(
        img_path=ORIGIN_IMG,
        wm_text=WATERMARK_TEXT,
        out_path=OUT_IMG,
        password_wm=PASSWORD_WM,
        password_img=PASSWORD_IMG,
    )
    print(f"[嵌入完成] 输出：{OUT_IMG}，水印 bit 长度 = {bit_len}")

    # 2. 从带水印图提取文字（不需要原图）
    wm_back = extract_text(
        img_path=OUT_IMG,
        bit_len=bit_len,
        password_wm=PASSWORD_WM,
        password_img=PASSWORD_IMG,
    )
    print(f"[提取结果] 还原水印 = {wm_back}")
