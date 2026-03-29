# To run this code you need to install the following dependencies:
# pip install google-genai

import mimetypes
import os
from google import genai
from google.genai import types


def save_binary_file(file_name, data):
    f = open(file_name, "wb")
    f.write(data)
    f.close()
    print(f"File saved to: {file_name}")


def generate():
    # Get API key from environment
    api_key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: No API key found in environment variables (GOOGLE_API_KEY or GEMINI_API_KEY)")
        return False
        
    client = genai.Client(
        api_key=api_key,
    )

    # 最新的预览模型名称
    model = "gemini-3.1-flash-image-preview"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""A cute golden retriever puppy running and playing happily on a lush green meadow, bright sunny spring afternoon, blue sky with white clouds, warm natural sunlight on the grass, fresh and vibrant colors, high-definition nature photography, 8K resolution, depth of field, lively and energetic"""),
            ],
        ),
    ]
    
    generate_content_config = types.GenerateContentConfig(
        image_config = types.ImageConfig(
            image_size="1K",  # 1024px
        ),
        response_modalities=[
            "IMAGE",
        ],
    )

    file_index = 0
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        if (
            chunk.parts is None
        ):
            continue
        if chunk.parts[0].inline_data and chunk.parts[0].inline_data.data:
            file_name = f"puppy_on_grass"
            file_index += 1
            inline_data = chunk.parts[0].inline_data
            data_buffer = inline_data.data
            file_extension = mimetypes.guess_extension(inline_data.mime_type)
            save_binary_file(f"{file_name}{file_extension}", data_buffer)
            print(f"\nSUCCESS! Image generated.")
            return True
        else:
            if chunk.text:
                print(chunk.text)

    print("\nFAILED: No image received")
    return False

if __name__ == "__main__":
    # Load environment variables from .env
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=os.path.expanduser("~/.openclaw/.env"))
    
    generate()
