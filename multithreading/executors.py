import concurrent.futures
import time

def helloworld(delay):
    time.sleep(delay)
    return f"Hello, world! after {delay} seconds"

with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(helloworld,3),
               executor.submit(helloworld,4),
               executor.submit(helloworld,2)]

    result1 = futures[0].result()
    result2 = futures[1].result()
    result3 = futures[2].result()
    
    print(result1)
    print(result2)
    print(result3)