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

    # Use Imagen 4.0
    model = "imagen-4.0-generate-001"
    
    prompt = """A beautiful young Asian woman with the same facial features as in reference picture, 
    wearing a beautiful elegant white wedding dress with tulle and lace, 
    standing on a scenic overlook by the ocean at sunset, 
    dramatic coastal cliffs in background, golden sunset lighting, 
    romantic wedding portrait, professional photography, 8K, high detail, 
    keep the face recognizable, preserve facial features, just change clothes and background"""
    
    print(f"Generating image with {model}...")
    print(f"Prompt: {prompt}")

    response = client.models.generate_images(
        model=model,
        prompt=prompt,
        config=types.GenerateImagesConfig(
            number_of_images=1,
            aspect_ratio="3:4",
            safety_filter_level="block_low_and_above",
            person_generation="allow_adult",
        )
    )

    if response.generated_images and len(response.generated_images) > 0:
        image = response.generated_images[0]
        if image.image:
            file_name = "girl_ocean_sunset_wedding.jpg"
            save_binary_file(file_name, image.image.image_bytes)
            print("\nSUCCESS! Image generated successfully with Imagen 4.0!")
            print("Location: " + os.path.abspath(file_name))
            return True
    
    print("\nFAILED: No image generated")
    print("Response: " + str(response))
    return False


if __name__ == "__main__":
    generate()
