import requests
import io
from PIL import Image

BASE_URL = 'http://127.0.0.1:8000/api/v1'

def print_result(name, res):
    if res.status_code in [200, 201]:
        print(f"✅ {name}: SUCCESS ({res.status_code})")
    else:
        print(f"❌ {name}: FAILED ({res.status_code}) - {res.text}")

def run_tests():
    print("Starting API Tests...\n")

    # 1. Countries API
    res = requests.get(f"{BASE_URL}/countries/")
    print_result("Countries List", res)

    res = requests.get(f"{BASE_URL}/countries/random/")
    print_result("Random Country", res)

    res = requests.get(f"{BASE_URL}/countries/top/area/")
    print_result("Top Countries by Area", res)

    # 2. Continents API
    res = requests.get(f"{BASE_URL}/continents/")
    print_result("Continents List", res)

    # 3. Daily Content API
    # Assuming there might be no country/photo of the day currently active,
    # so 404 is a valid conceptual response if not set up, but let's see.
    res = requests.get(f"{BASE_URL}/country-of-day/")
    print_result("Country of the Day", res)

    res = requests.get(f"{BASE_URL}/photo-of-day/")
    print_result("Photo of the Day", res)

    # 4. Quiz API
    res = requests.get(f"{BASE_URL}/quiz/random/")
    print_result("Random Quiz", res)

    res = requests.get(f"{BASE_URL}/quiz/types/")
    print_result("Quiz Types", res)
    
    # Let's try to check an answer if we got a quiz
    quiz_res = requests.get(f"{BASE_URL}/quiz/random/")
    if quiz_res.status_code == 200:
        quiz_data = quiz_res.json()
        if 'id' in quiz_data:
            quiz_id = quiz_data['id']
            # We don't know the exact answer, just testing the endpoint
            check_data = {
                "quiz_id": quiz_id,
                "answer": "Test Answer"
            }
            res = requests.post(f"{BASE_URL}/quiz/check/", json=check_data)
            print_result("Check Quiz Answer", res)

    # 5. AI Recognition API
    res = requests.get(f"{BASE_URL}/ai/results/")
    print_result("AI Results History", res)

    # Test Image Upload to AI endpoint
    try:
        # Create a tiny 1x1 image in memory
        img = Image.new('RGB', (1, 1), color='red')
        img_io = io.BytesIO()
        img.save(img_io, 'JPEG')
        img_io.seek(0)
        
        files = {
            'image': ('test_image.jpg', img_io, 'image/jpeg')
        }
        res = requests.post(f"{BASE_URL}/ai/recognize/", files=files)
        # Note: If the Gemini API key is invalid or quota exceeded, this might return 503
        print_result("AI Image Recognition", res)
    except Exception as e:
        print(f"❌ AI Image Recognition test failed with exception: {e}")

    print("\nAPI Tests Completed.")

if __name__ == "__main__":
    run_tests()
