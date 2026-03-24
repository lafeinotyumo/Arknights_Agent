import os
import sys
import json
import time
import re
from dotenv import load_dotenv
import dashscope
from brain.prompt_templates import AGENT_SYSTEM_PROMPT

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.append(project_root)

from core.vision_core import init_hardware, take_snapshot
# 💥 引入唯一的万能神卡！
from skills import skill_universal_click

load_dotenv()
dashscope.api_key = os.getenv("DASHSCOPE_API_KEY")

# =====================================================================
# 🔴 顶层主脑层 (Layer 3: Dynamic Tool Calling Agent)
# =====================================================================

def analyze_screen_and_decide(img_path, user_command):
    print("🧠 [主脑] 正在载入《罗德岛战术指导手册》，进行动态意图解析...")

    # 💥 架构解耦：直接从外部知识库读取 Prompt，并把长官的指令替换进去！
    # (这里用 replace 而不是 format，是为了防止 JSON 的大括号 {} 引起解析报错)
    prompt = AGENT_SYSTEM_PROMPT.replace("{user_command}", user_command)

    try:
        abs_img_path = f"file://{os.path.abspath(img_path)}"
        response = dashscope.MultiModalConversation.call(
            model='qwen-vl-max',
            messages=[{"role": "user", "content": [{"image": abs_img_path}, {"text": prompt}]}]
        )

        raw_text = response.output.choices[0].message.content[0]['text']
        import re
        match = re.search(r'\{.*\}', raw_text.replace('\n', ''), re.DOTALL)
        if match:
            json_str = match.group(0)
        else:
            json_str = raw_text.replace('```json', '').replace('```', '').strip()

        import json
        return json.loads(json_str)

    except Exception as e:
        print(f"❌ [主脑崩溃]: {e}")
        return {"current_ui_state": "未知", "is_goal_achieved": False, "reasoning": "API异常", "next_skill": "wait", "skill_parameter": None}

def run_agent_task(user_command):
    print(f"\n🚀 [系统] 收到战术指令：『{user_command}』。开始执行通用自动化序列...")

    max_steps = 6
    step = 1

    while step <= max_steps:
        img_path = os.path.join(project_root, "agent_current_view.png")
        take_snapshot(img_path)

        decision = analyze_screen_and_decide(img_path, user_command)

        print(f"📍 [情报] 当前界面: {decision.get('current_ui_state')}")
        print(f"🎯 [校验] 目标达成: {decision.get('is_goal_achieved')}")
        print(f"💭 [思考] {decision.get('reasoning')}")

        next_skill = decision.get('next_skill')
        target_text = decision.get('skill_parameter')

        if next_skill == "universal_click":
            print(f"🃏 [决策] 抽取万能卡牌，动态参数设定为: 【{target_text}】")
            # 💥 把参数传给神卡！
            skill_universal_click.execute(target_text)
            time.sleep(3)

        elif next_skill == "mission_accomplished":
            print("🎉 [大捷] 主脑判定指令已完成！等待下一项指示。")
            break

        elif next_skill == "wait":
            print("⏳ [决策] 等待画面加载...")
            time.sleep(3)

        else:
            print(f"⚠️ [警告] 未知技能 {next_skill}，休眠...")
            time.sleep(2)

        step += 1

    if step > max_steps:
        print("❌ [失败] 动作超时，指令中止。")

if __name__ == "__main__":
    init_hardware()
    print("\n" + "="*50)
    print("💎 罗德岛 PRTS 通用智能战术系统 (万能模式) 已上线 💎")
    print("="*50)

    while True:
        try:
            print("\n" + "-"*50)
            user_input = input("🎤 拉菲长官，请下达任意指令 (如'去采购中心看看'，输入 '退出' 结束) >> ")

            if user_input.strip() == "":
                continue
            if user_input.strip() in ["退出", "exit", "quit"]:
                print("👋 通信切断，拉菲宝宝辛苦啦！")
                break

            run_agent_task(user_input)

        except KeyboardInterrupt:
            print("\n👋 强制中断，系统关闭。")
            break