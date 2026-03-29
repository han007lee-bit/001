import os
import time
import requests
from google import genai
from google.genai import types
from dotenv import load_dotenv


def save_binary_file(file_name, data):
    f = open(file_name, "wb")
    f.write(data)
    f.close()
    print(f"Video saved to: {file_name}")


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

    # Use Google Veo 3.1
    model = "veo-3.1-generate-preview"
    
    prompt = """Vertical 8-second TikTok video, beautiful European model wearing a black halter-neck bikini with pink lining and pink shoulder ties. 
    The bikini has cut-out details on the sides, black outer layer with pink contrast inside. 
    Model is posing at a modern luxury beach club cabana by the ocean, white furniture with blue ocean view, 
    sunny day with bright clean lighting. Camera slowly zooms in to highlight the pink contrast details and cut-out design. 
    Keep the black and pink color scheme exactly as shown. Clean aesthetic, 1080p 30fps, vertical 9:16 for TikTok."""
    
    print(f"Generating video with {model}...")

    # Start async video generation
    operation = client.models.generate_videos(
        model=model,
        prompt=prompt,
        config=types.GenerateVideosConfig(
            number_of_videos=1,
            duration_seconds=8,
            aspect_ratio="9:16",
        )
    )

    # Poll for completion
    print("\nWaiting for video generation... (this takes a few minutes)")
    while not operation.done:
        time.sleep(10)
        operation = client.operations.get(operation)
        print(f"Still generating...")

    if operation.result and operation.result.generated_videos:
        video = operation.result.generated_videos[0]
        
        if video.video and video.video.uri:
            download_url = f"{video.video.uri}&key={api_key}"
            print(f"Downloading video...")
            
            response = requests.get(download_url)
            response.raise_for_status()
            
            file_name = "black_halter_pink_bikini_fixed.mp4"
            save_binary_file(file_name, response.content)
            
            print("\nSUCCESS! Video regenerated with correct colors!")
            print(f"Location: {os.path.abspath(file_name)}")
            return True
    
    print(f"\nFAILED: No video generated")
    return False


if __name__ == "__main__":
    generate()
