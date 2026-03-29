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

    # Use Google Veo 3.1 - Google's latest video generation model
    model = "veo-3.1-generate-preview"
    
    prompt = """Generate an 8-second vertical 9:16 TikTok product video for a leopard print bikini with red contrast binding. Beautiful European-American model with curvy body.

Scene breakdown:
0-3 seconds: Model walks slowly on a sunny golden beach, showcases the overall fit of the leopard red-edge bikini. Gentle breeze blows hair, natural walking motion.
3-8 seconds: Close-up shot showing the leopard print details, red contrast binding, and pearl metal buckle detail. Then cut to show the high-cut leg design of the bottom.
Camera moves smoothly, warm natural sunlight, vibrant colors, high quality 1080p 30fps, trendy TikTok style, perfect for product promotion.

End with a natural smile from the model.
"""
    
    print(f"Generating video with {model}...")
    print(f"Prompt: {prompt}")

    # Start async video generation
    operation = client.models.generate_videos(
        model=model,
        prompt=prompt,
        config=types.GenerateVideosConfig(
            number_of_videos=1,
            duration_seconds=8,
            aspect_ratio="9:16",  # Vertical for TikTok
        )
    )

    # Poll for completion
    print("\nWaiting for video generation to complete... (this can take a few minutes)")
    while not operation.done:
        time.sleep(10)
        operation = client.operations.get(operation)
        print(f"Still generating... please wait")

    if operation.result and operation.result.generated_videos:
        video = operation.result.generated_videos[0]
        
        if video.video and video.video.uri:
            # Video is available via URI - add API key as query parameter
            download_url = f"{video.video.uri}&key={api_key}"
            print(f"Downloading video from: {download_url}")
            
            response = requests.get(download_url)
            response.raise_for_status()
            
            file_name = "leopard_red_border_bikini_tiktok.mp4"
            save_binary_file(file_name, response.content)
            
            print(f"\n✅ SUCCESS! Video generated successfully with Google Veo 3.1!")
            print(f"📍 Location: {os.path.abspath(file_name)}")
            print(f"⏱  Duration: 8 seconds")
            print(f"📐 Aspect ratio: 9:16 (vertical for TikTok)")
            return True
        elif video.video and video.video.video_bytes:
            file_name = "leopard_red_border_bikini_tiktok.mp4"
            save_binary_file(file_name, video.video.video_bytes)
            print(f"\n✅ SUCCESS! Video generated successfully with Google Veo 3.1!")
            print(f"📍 Location: {os.path.abspath(file_name)}")
            print(f"⏱  Duration: 8 seconds (vertical 9:16 for TikTok)")
            return True
    
    print(f"\n❌ FAILED: No video generated")
    print(f"Operation result: {operation.result}")
    return False


if __name__ == "__main__":
    generate()
