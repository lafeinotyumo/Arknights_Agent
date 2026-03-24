import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.append(project_root)

from core.vision_core import tap_by_ocr
# 💥 引入 Airtest 的物理触控接口，准备进行盲点打击！
from airtest.core.api import touch

# =====================================================================
# 🟡 业务技能层 (Layer 2: Universal Skill)
# =====================================================================

def execute(target_text):
    if not target_text:
        return {"skill": "universal_click", "status": "failed", "error": "缺少 target_text 参数"}

    print(f"✨ [Skill] 正在发动万能技能：试图点击【{target_text}】...")

    # 1. 优先呼叫 OCR 狙击手进行常规打击
    success = tap_by_ocr(target_text)

    # 2. 🛡️ 终极防线：视觉死角兜底机制 (Fallback)
    # 如果 OCR 瞎了，并且主脑要求点击的刚好是那几个极其特殊的艺术字
    if not success:
        if "开始行动" in target_text:
            print("⚠️ [Skill 警告] OCR 狙击手被敌方艺术字致盲！触发『罗德岛专属物理兜底协议』！")

            # 在 1920x1080 分辨率下，右下角橙色大菱形的绝对中心点
            fallback_x, fallback_y = 1750, 850

            print(f"🎯 [执行层] 强制注入物理坐标 P({fallback_x}, {fallback_y}) 进行盲点打击！")
            touch([fallback_x, fallback_y], duration=0.2)

            # 强行逆天改命，宣告成功！
            success = True

    if success:
        return {
            "skill": "universal_click",
            "target": target_text,
            "status": "success",
            "step_log": [f"成功锁定并点击了【{target_text}】(或已触发坐标兜底)"],
            "error": None
        }
    else:
        return {
            "skill": "universal_click",
            "target": target_text,
            "status": "failed",
            "step_log": [f"尝试搜索【{target_text}】"],
            "error": f"画面中未找到【{target_text}】，且未触发兜底规则"
        }