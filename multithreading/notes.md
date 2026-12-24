### Thread

- a thread is a smallest independent unit of code or program which gets executed in the cpu.
- Python is a single threaded language because GIL(Global Interpreter Lock) lets only one thread to get access of interpreter to execute the bytecode. hence it is a single threaded although you can create multiple threads.
- without join(), all threads start but main thread doesn't wait for all the threads to complete.
- But if we ask main thread to wait for the all the threads to complete then actual time spent to complete the threads will be the time of thread with max time.
- When you want to run IO bound tasks, use threads, why because an IO task waits for response, so as soon as a task goes on sleep or wait, the task releases the GIL to avoid CPU from being idle, and immediately a new IO bound thread acquires the GIL and initiates the task.
- Since the thread goes to sleep for IO bound task, and CPU becomes idle, and we dont want it to stay ideal we context switch to new IO thread, so multithreading is enough for IO bound tasks. i.e concurrency is sufficient.
- During concurrency between Adder and subtractor threads, if the range of numbers is small like 100, or 1000, the context switching wont occur in between of thread execution but if the values range is too big and adder thread takes longer time to execute then in between the OS will do context switching.
- OS doesn't do context switchign very often or in short durations otherwise the execution time increases or the overhead increases.



### Processes:

- when you want to run CPU bound tasks use processes to achieve the task in parallel.
- CPU bound tasks doesn't wait for any external resources' response or user's input, so CPU never goes ideal throughout that task, so we will need to run the task parallely to complete it faster hence we need to create multiple processes.
- in true sense, parallelism is achieved through multi-processing but not multi-threading in Python however, in other languages, multi-threading gives true parallelism.

### asyncio:

- coroutine: Non blocking asynchoronous method which is executed in asyncio.
- define the method with async def, then await keyword on the method call, in asyncio.run() method, we pass the top level async method to initiate the Event loop. You must never call run() within another async method on the same Event loop, otherwise it would throw a • RuntimeError: asyncio.run() cannot be called from a running event loop.
- the async method is called a coroutine and the async method when plainly called like - `fetch_data()`, it will only return a coroutine object but it wont actually start executing, it will only start executing when you await on the coroutine, i.e. `await fetch_data()`. 
- Now, if we have written below lines then, we first get result 1 and then get result 2 like sequencial execution.

```result 1 = await fetch_data()
result 2 = await fetch_data()```

- if we want to run our coroutines concurrently then we have to create tasks using asyncio.create_task(fetch_data())
```task_1 = asyncio.create_task(fetch_data())
task_2 = asyncio.create_task(fetch_data())

result_1 = await task_1
result_2 = await task_2```

as soon as the task 1 runs and goes on wait, waiting for IO response, the next task also runs, it doesn't wait until task 1 completes.

- Hoever if we want to wait for 2 tasks to complete and then start another then we create 2 tasks & await on 2 tasks first, and then create last task and await on it.


