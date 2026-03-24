import os
import sys

# 强行把项目根目录塞进环境变量
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.append(project_root)

from rapidocr_onnxruntime import RapidOCR
from core.vision_core import init_hardware, take_snapshot

# =====================================================================
# 🔍 本地 OCR 极速引擎实时测试 (填坑修复版)
# =====================================================================

def test_our_new_eyes():
    print("🚀 [系统] 正在启动 RapidOCR 引擎...")
    engine = RapidOCR()

    # 1. ⚠️ 绝对路径修复！强行指定图片保存在项目根目录下！
    abs_img_path = os.path.join(project_root, "temp_vision.png")

    # 唤醒物理基建，把绝对路径传给它
    init_hardware()
    img_path = take_snapshot(abs_img_path)

    if not os.path.exists(img_path):
        print(f"❌ [错误] 截图失败了，找不到 {img_path}！")
        return

    print(f"\n👁️ [视觉] 正在全图扫描 {img_path}...")

    # 2. 执行识别！
    result, elapse = engine(img_path)

    # 3. ⚠️ 修复 RapidOCR 更新导致的列表报错！
    # 如果 elapse 是个列表 [det_耗时, cls_耗时, rec_耗时]，我们给它求个总和！
    total_time = sum(elapse) if isinstance(elapse, list) else elapse

    if result:
        print(f"✅ [成功] 扫描完毕！总耗时: {total_time:.2f} 秒。发现以下高置信度文字：\n")
        print("-" * 50)
        for item in result:
            box = item[0]
            text = item[1]
            confidence = float(item[2]) # 强行转成浮点数，以防万一

            if confidence > 0.7:
                # 极其精准的中心点计算
                center_x = int((box[0][0] + box[1][0]) / 2)
                center_y = int((box[0][1] + box[2][1]) / 2)
                print(f"📝 发现文字:【{text}】 | 中心坐标: P({center_x}, {center_y}) | 置信度: {confidence:.2f}")
        print("-" * 50)
    else:
        print("⚠️ [警告] 画面里什么文字都没找到！")

if __name__ == "__main__":
    test_our_new_eyes()