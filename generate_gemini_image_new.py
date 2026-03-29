import requests
import base64
from PIL import Image
from io import BytesIO
import os

# ===================== 全局配置参数（硬编码最新的API Key）=====================
# 1. 你的Google API Key
GOOGLE_API_KEY = "AIzaSyBAjg-V70weAP1yUdB6fSXxza-IHwXcj2w"

# 2. 自定义请求地址前缀（官方默认即可，支持代理/自定义端点）
API_BASE_URL = "https://generativelanguage.googleapis.com"

# 3. 模型官方名称（固定，不可修改）
MODEL_NAME = "gemini-3-pro-image-preview"

# 4. 生成参数
PROMPT = "A cute puppy playing on green grass, bright sunshine, vibrant colors, high definition photograph" # 提示词
IMAGE_RESOLUTION = "1024x1024" # 分辨率：1024x1024 / 512x512 / 2048x2048
IMAGE_COUNT = 1 # 生成图片数量
SAVE_PATH = "dog_on_grass.jpg" # 本地保存路径
# ==================================================================

def generate_and_save_image():
    """直接通过HTTP API调用生成图片"""
    try:
        # 构建API URL
        url = f"{API_BASE_URL}/v1beta/models/{MODEL_NAME}:generateContent?key={GOOGLE_API_KEY}"
        
        # 构建请求体
        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": PROMPT}
                    ]
                }
            ],
            "generationConfig": {
                "image_generation": {
                    "resolution": IMAGE_RESOLUTION,
                    "imageCount": IMAGE_COUNT
                }
            }
        }
        
        print(f"Generating image with {MODEL_NAME}...")
        print(f"Prompt: {PROMPT}")
        print(f"Resolution: {IMAGE_RESOLUTION}")
        print(f"Using API Key: {GOOGLE_API_KEY}")
        
        # 发送请求
        response = requests.post(url, json=payload, timeout=120)
        print(f"Response status: {response.status_code}")
        response.raise_for_status()
        data = response.json()
        
        # 解析响应
        if "candidates" in data and len(data["candidates"]):
            candidate = data["candidates"][0]
            if "content" in candidate and "parts" in candidate["content"]:
                for part in candidate["content"]["parts"]:
                    if "image" in part:
                        # 获取base64编码的图片数据
                        img_base64 = part["image"]["imageBytes"]
                        
                        # base64解码 → 转为图片 → 保存为JPG
                        img_data = base64.b64decode(img_base64)
                        img = Image.open(BytesIO(img_data)).convert("RGB")
                        img.save(SAVE_PATH, "JPEG", quality=95)
                        
                        print(f"\nSUCCESS: Image generated!")
                        print(f"Saved to: {os.path.abspath(SAVE_PATH)}")
                        return True
                    elif "text" in part:
                        print(f"Model returned text: {part['text']}")
        
        print("\nFAILED: No image data found in response")
        print(f"Full response: {data}")
        return False
                    
    except Exception as e:
        print(f"\nFAILED: {str(e)}")
        return False

if __name__ == "__main__":
    generate_and_save_image()
