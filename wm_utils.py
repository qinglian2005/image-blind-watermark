# -*- coding: utf-8 -*-
"""
blind_watermark 通用工具封装
- 支持中文路径读写（OpenCV 原生 imread/imwrite 不支持非 ASCII 路径，这里用 imdecode/imencode 兜底）
- 文字水印 / 图片水印的嵌入与提取
依赖：pip install blind-watermark opencv-python numpy pywavelets
"""
import os
import cv2
import numpy as np
from blind_watermark import WaterMark, bw_notes

# 关闭每次运行的欢迎提示
bw_notes.close()


# ---------- 中文路径读写 ----------
def imread_unicode(path, flags=cv2.IMREAD_COLOR):
    """支持中文路径的读图"""
    data = np.fromfile(path, dtype=np.uint8)
    img = cv2.imdecode(data, flags)
    if img is None:
        raise FileNotFoundError(f"图片读取失败: {path}")
    return img


def imwrite_unicode(path, img, params=None):
    """支持中文路径的写图"""
    ext = os.path.splitext(path)[1]
    ok, buf = cv2.imencode(ext, img, params or [])
    if not ok:
        raise IOError(f"图片编码失败: {path}")
    buf.tofile(path)


# ---------- 文字水印 ----------
def embed_text(img_path, wm_text, out_path, password_wm=1, password_img=1):
    """
    给图片嵌入文字盲水印。
    :param img_path: 原图路径
    :param wm_text: 要隐藏的文字（支持中文）
    :param out_path: 输出图片路径
    :return: 水印 bit 长度（提取时要填回 wm_shape）
    """
    bwm = WaterMark(password_wm=password_wm, password_img=password_img)
    bwm.read_img(img=imread_unicode(img_path))
    bwm.read_wm(wm_text, mode="str")
    bit_len = len(bwm.wm_bit)
    embed_img = bwm.embed()
    imwrite_unicode(out_path, embed_img, [cv2.IMWRITE_JPEG_QUALITY, 95])
    return bit_len


def extract_text(img_path, bit_len, password_wm=1, password_img=1):
    """
    从带水印图片提取文字盲水印（无须原图）。
    :param bit_len: 嵌入时返回的水印 bit 长度
    :return: 还原出的文字
    """
    bwm = WaterMark(password_wm=password_wm, password_img=password_img)
    return bwm.extract(
        embed_img=imread_unicode(img_path),
        wm_shape=bit_len,
        mode="str",
    )


# ---------- 图片水印 ----------
def embed_image_wm(img_path, wm_img_path, out_path, password_wm=1, password_img=1):
    """
    给图片嵌入一张二值图片作为盲水印（如 logo、印章、二维码）。
    :return: (水印高度, 水印宽度)，提取时填回 wm_shape
    """
    wm_gray = imread_unicode(wm_img_path, flags=cv2.IMREAD_GRAYSCALE)
    h, w = wm_gray.shape
    wm_bit = (wm_gray.flatten() > 128)  # 二值化，绕开库内不支持中文路径的 imread
    bwm = WaterMark(password_wm=password_wm, password_img=password_img)
    bwm.read_img(img=imread_unicode(img_path))
    bwm.read_wm(wm_bit, mode="bit")
    embed_img = bwm.embed()
    imwrite_unicode(out_path, embed_img)
    return h, w


def extract_image_wm(img_path, wm_shape, out_wm_path, password_wm=1, password_img=1):
    """提取图片水印并保存为文件。wm_shape=(高, 宽)，嵌入时返回。"""
    bwm = WaterMark(password_wm=password_wm, password_img=password_img)
    embed_img = imread_unicode(img_path)
    bwm.wm_size = int(np.array(wm_shape).prod())
    wm_avg = bwm.bwm_core.extract(img=embed_img, wm_shape=wm_shape)
    wm = bwm.extract_decrypt(wm_avg)
    wm_img = 255 * wm.reshape(wm_shape[0], wm_shape[1])
    imwrite_unicode(out_wm_path, wm_img)
