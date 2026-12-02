# -*- coding: utf-8 -*-
"""
示例 2：图片盲水印 —— 把一张 logo / 印章 / 二维码藏进原图，再提取还原
用法：改下面配置区路径后运行。
"""
from wm_utils import embed_image_wm, extract_image_wm

# ============ 配置区 ============
ORIGIN_IMG = "原图.jpg"          # 原图路径
WM_IMG = "水印logo.png"           # 要隐藏的二值图片（黑白 logo / 印章 / 二维码）
OUT_IMG = "带图片水印图.png"      # 嵌入后的输出
OUT_WM = "提取出的水印.png"        # 提取还原出的图片
PASSWORD_WM = 123456
PASSWORD_IMG = 1
# ================================

if __name__ == "__main__":
    # 1. 嵌入图片水印，返回水印尺寸 (高, 宽)
    wm_shape = embed_image_wm(
        img_path=ORIGIN_IMG,
        wm_img_path=WM_IMG,
        out_path=OUT_IMG,
        password_wm=PASSWORD_WM,
        password_img=PASSWORD_IMG,
    )
    print(f"[嵌入完成] 输出：{OUT_IMG}，水印尺寸 (高,宽) = {wm_shape}")

    # 2. 提取图片水印并保存
    extract_image_wm(
        img_path=OUT_IMG,
        wm_shape=wm_shape,
        out_wm_path=OUT_WM,
        password_wm=PASSWORD_WM,
        password_img=PASSWORD_IMG,
    )
    print(f"[提取完成] 还原图片：{OUT_WM}")
