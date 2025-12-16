import threading
import time

def brew_chai():
    print(f"{threading.current_thread().name} started")
    count = 1
    for i in range(100_000_000):
        count += 1
    print(f"{threading.current_thread().name} finished") 
    
        
order_thread = threading.Thread(target=brew_chai, name="barishta 1")
fulfil_thread =  threading.Thread(target=brew_chai, name="barishta 2")

start = time.time()
order_thread.start()
fulfil_thread.start()
order_thread.join()
fulfil_thread.join()
end = time.time()

print(f"All order completed!! time taken {end-start:.2f}")   