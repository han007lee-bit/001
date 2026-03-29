import os
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv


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

    model = "veo-3.1-generate-preview"
    
    prompt = """Vertical 8-second TikTok video, beautiful female model wearing black halter-neck bikini walking slowly on a tropical beach at sunset."""
    
    print(f"Starting generation...")
    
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

    print(f"\nInitial operation: {dir(operation)}")
    print(f"\nOperation done: {operation.done}")
    
    # Poll for completion
    while not operation.done:
        time.sleep(10)
        operation = client.operations.get(operation)
        print(f"Still generating...")

    print(f"\nOperation complete!")
    print(f"Result: {operation.result}")
    if operation.result:
        print(f"\nGenerated videos: {dir(operation.result)}")
        if hasattr(operation.result, 'generated_videos'):
            print(f"Has generated_videos: {len(operation.result.generated_videos)}")
            video = operation.result.generated_videos[0]
            print(f"\nVideo attributes: {dir(video)}")
            if hasattr(video, 'video'):
                print(f"Video: {dir(video.video)}")
    
    return False


if __name__ == "__main__":
    generate()
