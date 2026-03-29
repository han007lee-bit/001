import os
from google import genai
from dotenv import load_dotenv

# 加载环境变量
load_dotenv(dotenv_path=os.path.expanduser("~/.openclaw/.env"))

api_key = os.getenv("GOOGLE_API_KEY")
print(f"API Key: {api_key}")
print(f"Length: {len(api_key) if api_key else 0}")

client = genai.Client(api_key=api_key)

try:
    # 尝试列出可用模型
    print("\nChecking available models...")
    models = list(client.models.list())
    print(f"Found {len(models)} available models:")
    for model in models:
        print(f"  - {model.name}")
        
except Exception as e:
    print(f"\nError checking models: {str(e)}")
