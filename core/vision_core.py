import os
import sys
import re
import json
import time
import logging  # 💥 新增这一行：引入 Python 标准日志库
from dotenv import load_dotenv
from airtest.core.api import *
from rapidocr_onnxruntime import RapidOCR

# =====================================================================
# 🔇 强制封印 Airtest 的啰嗦日志！
# 必须放在 import airtest 之后的最顶层！
# =====================================================================
logger = logging.getLogger("airtest")
logger.setLevel(logging.ERROR)

# =====================================================================
# 🟢 终极战术视觉 Core (OCR 精确制导版)
# =====================================================================

# 下面的代码保持不变...
print("🚀 [系统] 正在预热 RapidOCR 战术目镜...")
ocr_engine = RapidOCR()

def init_hardware():
    print("🔧 [基建层] 启动物理引擎...")
    connect_device("Android://127.0.0.1:5037/127.0.0.1:16384?cap_method=JAVACAP&ori_method=ADBORI")
    print("✅ [基建层] 模拟器神经连接同步完成！")

def take_snapshot(local_save_path="temp_vision.png"):
    """终极物理快门：隔离安卓与 Windows 路径"""
    dev = device()
    remote_path = "/data/local/tmp/agent_temp_vision.png"
    dev.adb.shell(f"screencap -p {remote_path}")
    dev.adb.pull(remote_path, local_save_path)
    return local_save_path

def tap_by_ocr(target_text):
    """
    全新原子技能：通过文字直接精准点击！
    """
    print(f"👁️ [视觉层] 启动战术目镜，全屏搜索: 【{target_text}】...")

    # 获取项目绝对路径，保证图片不乱跑
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    img_path = os.path.join(project_root, "temp_vision.png")

    # 截屏
    take_snapshot(img_path)

    # 执行极速 OCR 扫描
    result, elapse = ocr_engine(img_path)

    if result:
        for item in result:
            box = item[0]
            text = item[1]
            confidence = float(item[2])

            # 🛡️ 智能模糊匹配：只要目标词包含在识别出的文字里就行！
            # 比如找 "CE-4"，即使它扫出来是 "行动CE-4"，也能精准匹配！
            if target_text in text and confidence > 0.6:
                # 计算中心点
                center_x = int((box[0][0] + box[1][0]) / 2)
                center_y = int((box[0][1] + box[2][1]) / 2)

                print(f"🎯 [执行层] 锁定目标文字【{text}】于 P({center_x}, {center_y})，执行物理打击！")
                touch([center_x, center_y], duration=0.2)
                return True

    print(f"❌ [视觉层] 画面中未找到包含【{target_text}】的有效文字。")
    return False

# =====================================================================
# 终极测试入口
# =====================================================================
if __name__ == "__main__":
    init_hardware()
    # 让你见识一下什么叫降维打击！
    tap_by_ocr("终端")