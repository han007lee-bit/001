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
    
    prompt = """Vertical 8-second TikTok video, beautiful Western model wearing a black and pink color-block one-shoulder bikini. 
    Model walking on a unique black volcanic sand beach in Hawaii, dramatic dark black sand contrast with pink bikini, 
    ocean waves in background, bright sunny day, dramatic lighting. 
    Camera slowly orbits around to show off the asymmetric one-shoulder design. 
    Smooth cinematic camera movement, 1080p 30fps, vertical 9:16 for TikTok, fashion editorial style."""
    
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
            
            file_name = "blackpink_one_shoulder_bikini.mp4"
            save_binary_file(file_name, response.content)
            
            print("\nSUCCESS! Video generated!")
            print(f"Location: {os.path.abspath(file_name)}")
            return True
    
    print(f"\nFAILED: No video generated")
    return False


if __name__ == "__main__":
    generate()
