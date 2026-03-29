import sys
import os
# Force UTF-8 encoding for everything
os.environ["PYTHONIOENCODING"] = "utf-8"
sys.setdefaultencoding("utf-8") if hasattr(sys, 'setdefaultencoding') else None

import openai
import base64
from PIL import Image
from io import BytesIO
from dotenv import load_dotenv

# 从.env文件加载Nano Banana Pro配置
load_dotenv(dotenv_path=os.path.expanduser("~/.openclaw/.env"))

# ===================== 从环境变量读取配置 =====================
API_KEY = os.getenv("OPENCLAW_CUSTOM_MODEL_1_API_KEY", "")
# Ensure API Key is ASCII-only, strip any invisible characters
if API_KEY:
    API_KEY = ''.join([c for c in API_KEY if ord(c) < 128 and c.isprintable()])

BASE_URL = os.getenv("OPENCLAW_CUSTOM_MODEL_1_BASE_URL", "https://www.nananobanana.com/api/v1")
MODEL_NAME = os.getenv("OPENCLAW_CUSTOM_MODEL_1_NAME", "nano-banana-pro")

# 生成参数 - ALL ENGLISH to avoid encoding issues
PROMPT = "A cute golden retriever puppy running and playing happily on a lush green meadow, bright sunny spring afternoon, blue sky with white clouds, warm natural sunlight on the grass, fresh and vibrant colors, high-definition nature photography, 8K resolution, depth of field, lively and energetic"
SIZE = "1024x1024"
SAVE_PATH = "dog_on_grass_nano.jpg"
# ==================================================================

def generate_and_save_image():
    """调用Nano Banana Pro API (兼容OpenAI格式)生成图片"""
    try:
        print(f"Generating image with {MODEL_NAME}...")
        print(f"Prompt: {PROMPT}")
        print(f"Size: {SIZE}")
        
        if not API_KEY or API_KEY == "你的NanoBanana_API_KEY":
            print("\nERROR: API Key not set! Please check your ~/.openclaw/.env file")
            return False

        # 配置OpenAI客户端指向Nano Banana Pro
        client = openai.OpenAI(
            api_key=API_KEY.strip(),
            base_url=BASE_URL.strip()
        )

        # 使用OpenAI图像生成接口格式
        response = client.images.generate(
            model=MODEL_NAME.strip(),
            prompt=PROMPT,
            size=SIZE,
            n=1,
            response_format="b64_json"
        )

        # 解析返回结果
        for data in response.data:
            if hasattr(data, 'b64_json') and data.b64_json:
                # base64解码 -> 转为图片 -> 保存
                img_data = base64.b64decode(data.b64_json)
                img = Image.open(BytesIO(img_data)).convert("RGB")
                img.save(SAVE_PATH, "JPEG", quality=95)
                
                print(f"\nSUCCESS: Image generated!")
                print(f"Saved to: {os.path.abspath(SAVE_PATH)}")
                return True
            elif hasattr(data, 'url') and data.url:
                # 如果返回的是URL，下载图片
                import requests
                img_response = requests.get(data.url)
                img = Image.open(BytesIO(img_response.content)).convert("RGB")
                img.save(SAVE_PATH, "JPEG", quality=95)
                
                print(f"\nSUCCESS: Image generated!")
                print(f"Saved to: {os.path.abspath(SAVE_PATH)}")
                return True

        print("\nFAILED: No image data found in response")
        print(f"Response: {response}")
        return False

    except Exception as e:
        print(f"\nFAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    generate_and_save_image()
