from multiprocessing import Process
import time

def brew_chai():
    print(f"Taken order")
    count = 1
    print(count)
    for i in range(100_000_000):
        count += 1
    print(f"Completed order")
    
if __name__ == "__main__":
            
    order_process = Process(target=brew_chai, name="barishta 1")
    fulfil_process =  Process(target=brew_chai, name="barishta 2")

    start = time.time()
    order_process.start()
    fulfil_process.start()
    order_process.join()
    fulfil_process.join()
    end = time.time()

    print(f"All order completed!! time taken {end-start:.2f}")   