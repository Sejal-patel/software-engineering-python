import threading
import time

def helloworld(delay):
    time.sleep(delay)
    print(f"Hello, world! from thread- {threading.current_thread().name}")


start = time.perf_counter()
thread1 = threading.Thread(target=helloworld, args=(3,), name="thread-1")
thread2 = threading.Thread(target=helloworld, args=(4,), name="thread-2")
thread3 = threading.Thread(target=helloworld, args=(2,), name="thread-3")


thread1.start()
thread2.start()
thread3.start()

end = time.perf_counter()
print(f"Execution Time: {end - start}")

