# Developed a python script that uses multi-threading to download images from a list of URLs concurrently. The script uses the ThreadPoolExecutor from the concurrent.futures module to manage a pool of threads that fetch images from the provided URLs. 
#It also implements error handling to retry failed downloads and logs the results of each download attempt.

import time
import concurrent.futures
import requests
from pathlib import Path
import uuid

def get_photos_dir():
    photos_dir = Path(__file__).resolve().parent / "photos"
    photos_dir.mkdir(exist_ok=True)
    return photos_dir

# Here our function is executed concurrently using threads, which means that each function call will start immediately without waiting for the previous one to finish. This results in a total execution time that is approximately equal to the longest individual sleep time.

def fetch_images(image_url, photos_dir):
    response = requests.get(image_url, timeout=30)
    response.raise_for_status()  # Raise an exception for HTTP errors
    content_type = response.headers.get('Content-Type',"").split(';')[0]
    if not content_type.startswith('image/'):
        raise ValueError(f"Invalid content type: {content_type}")
    
    # custom error throwing for testing purposes 
    dimension = image_url.split("/")[-2]
    if dimension == "200":
        raise ValueError("Image with height 200 is not accepted for testing purposes")

    image_name = photos_dir / f"{str(uuid.uuid4())}.jpg"
    with open(image_name, 'wb') as image_file:
        image_file.write(response.content)
    return image_name
    

def run_threads(urls, photos_dir):
    images = []
    pending = list(urls)
    failed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        for _ in range(2):
            print("================================")
            print(f"Attempt {_+1} of 2")
            print("================================")
            if not pending:
                break
            print(f"Available workers: ", executor._max_workers)
            threads = {executor.submit(fetch_images, image_url, photos_dir): image_url for image_url in pending}
            retry_urls = []
            for task in concurrent.futures.as_completed(threads):
                url = threads[task]
                try:
                    image_path = task.result()
                    print(f"Image downloaded: {image_path}") # exception is only raised when called the result of the threads
                    images.append(image_path)
                except Exception as e:
                    print(f"Exception Occurred for the task: {e}")
                    if (
                        isinstance(e, requests.HTTPError)
                        and e.response is not None
                        and e.response.status_code == 401
                    ):
                        failed.append(url)
                    else:
                        retry_urls.append(url)
            
            pending = retry_urls

        failed.extend(pending) #if there are any urls left in pending after 2 attempts then we will add them to failed list
        
    if len(images) == len(urls):
        print("All images were downloaded successfully.")

    
    for failed_url in failed:
        print(f"Failed to download image from: {failed_url}")
    
    return images, failed

if __name__ == "__main__":
    urls = ["https://picsum.photos/200/300","https://picsum.photos/300/300","https://picsum.photos/200/700","https://picsum.photos/400/300","https://picsum.photos/500/300"]
    photos_dir = get_photos_dir()
    start = time.perf_counter()
    run_threads(urls, photos_dir)
    finish = time.perf_counter()
    print(f"Completed in {round(finish-start, 2)} seconds ...")