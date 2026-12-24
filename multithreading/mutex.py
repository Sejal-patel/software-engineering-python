import threading

shared_variable = 0


def addr():
    global shared_variable
    for _ in range(10000000):        
        shared_variable += 1

def subtr():
    global shared_variable
    for _ in range(10000000):
        shared_variable -= 1


t1 = threading.Thread(target=addr)
t2 = threading.Thread(target=subtr)


t1.start()
t2.start()
# t1.join()
# t2.join()
print(shared_variable)