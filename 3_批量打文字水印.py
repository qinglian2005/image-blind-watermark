# -*- coding: utf-8 -*-
"""
示例 3：批量给一个文件夹里的图片打同一文字盲水印
- 支持 jpg / jpeg / png / bmp / webp
- 提取核验时：同一文字的 bit 长度固定，记下下面打印的 bit_len 即可批量提取
"""
import os
import glob
from wm_utils import embed_text, extract_text

# ============ 配置区 ============
INPUT_DIR = "待水印图片"        # 原图所在文件夹
OUTPUT_DIR = "已打水印图片"      # 输出文件夹（自动创建）
WATERMARK_TEXT = "保密素材-禁止外传-2026"
PASSWORD_WM = 123456
PASSWORD_IMG = 1
IMG_EXTS = ("*.jpg", "*.jpeg", "*.png", "*.bmp", "*.webp")
# ================================

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    files = []
    for ext in IMG_EXTS:
        files += glob.glob(os.path.join(INPUT_DIR, ext))
    if not files:
        print(f"在 {INPUT_DIR} 没有找到图片，请先放入原图。")
        raise SystemExit

    bit_len = None
    for idx, img_path in enumerate(files, 1):
        name = os.path.basename(img_path)
        out_path = os.path.join(OUTPUT_DIR, name)
        bit_len = embed_text(
            img_path=img_path,
            wm_text=WATERMARK_TEXT,
            out_path=out_path,
            password_wm=PASSWORD_WM,
            password_img=PASSWORD_IMG,
        )
        print(f"[{idx}/{len(files)}] {name}  ->  {out_path}")

    print(f"\n全部完成。水印 bit 长度 = {bit_len}（提取核验时填回）")
    print("批量核验示例：")
    print(f'  wm = extract_text(r"已打水印图片\\某图.jpg", bit_len={bit_len}, '
          f"password_wm={PASSWORD_WM}, password_img={PASSWORD_IMG})")
