import asyncio
from os.path import exists

import edge_tts
import os

# --- 配置区域 ---
INPUT_FILE = "./resource/2023_12_1/D.txt"  # 你的文本文件路径
OUTPUT_FILE = ".mp3"    # 输出的音频路径
VOICE = "en-US-AriaNeural"    # 发音人 (推荐: en-US-AriaNeural, en-US-GuyNeural)
RATE = "+0%"                  # 语速控制 (例如: +10%, -5%



# )
PITCH = "+0Hz"                # 音调控制

async def convert_txt_to_mp3():
    # 1. 检查文件是否存在
    if not os.path.exists(INPUT_FILE):
        print(f"错误: 找不到文件 {INPUT_FILE}")
        return

    # 2. 读取文本内容
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        print("警告: 文本文件为空")
        return

    print(f"正在转换 '{INPUT_FILE}' (共 {len(text)} 个字符)...")

    # 3. 初始化 edge-tts
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)

    input=INPUT_FILE.split("/")
    rear=input[3].split(".")[0]
    out = "./result/" + input[2] +"/"+rear + ".mp3"
    oD=out.split("/")[0]+"/"+out.split("/")[1]+"/"+out.split("/")[2]
    print(oD)
    if not os.path.exists(oD):
        os.makedirs(oD,exist_ok=True)
    # print(out)


    # 4. 执行转换并保存
    try:
        await communicate.save(out)
        print(f"✅ 转换成功！音频已保存至: {out}")
    except Exception as e:
        print(f"❌ 转换失败: {e}")

if __name__ == "__main__":
    # 运行异步任务
    asyncio.run(convert_txt_to_mp3())