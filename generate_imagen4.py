import mimetypes
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv


def save_binary_file(file_name, data):
    f = open(file_name, "wb")
    f.write(data)
    f.close()
    print(f"File saved to: {file_name}")


def generate():
    # Load environment
    load_dotenv(dotenv_path=os.path.expanduser("~/.openclaw/.env"))
    api_key = os.environ.get("GOOGLE_API_KEY")
    
    if not api_key:
        print("ERROR: No API key found")
        return False

    client = genai.Client(
        api_key=api_key,
    )

    # Use Imagen 4.0 - Google's official image generation model
    # Your API key has access to this model according to the model list
    model = "imagen-4.0-generate-001"
    
    prompt = "A cute golden retriever puppy running and playing happily on a lush green meadow, bright sunny spring afternoon, blue sky with white clouds, warm natural sunlight on the grass, fresh and vibrant colors, high-definition nature photography, 8K resolution, depth of field, lively and energetic"
    
    print(f"Generating image with {model}...")
    print(f"Prompt: {prompt}")

    response = client.models.generate_images(
        model=model,
        prompt=prompt,
        config=types.GenerateImagesConfig(
            number_of_images=1,
            aspect_ratio="1:1",
            safety_filter_level="block_low_and_above",
            person_generation="allow_adult",
        )
    )

    if response.generated_images and len(response.generated_images) > 0:
        image = response.generated_images[0]
        if image.image:
            file_name = "puppy_on_grass_imagen4.jpg"
            save_binary_file(file_name, image.image.image_bytes)
            print(f"\n✅ SUCCESS! Image generated successfully with Imagen 4.0!")
            print(f"📍 Location: {os.path.abspath(file_name)}")
            return True
    
    print(f"\n❌ FAILED: No image generated")
    print(f"Response: {response}")
    return False


if __name__ == "__main__":
    generate()
