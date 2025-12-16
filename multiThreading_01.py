import threading 
import time

def take_order():
    for i in range(4):
        print(f"Taken order for #{i}")
        time.sleep(2)
        
def fulfil_order():
    for i in range(4):
        print(f"Completed order for #{i}")
        time.sleep(2)
        
        
order_thread = threading.Thread(target=take_order)
fulfil_thread =  threading.Thread(target=fulfil_order)

order_thread.start()
fulfil_thread.start()

order_thread.join()
fulfil_thread.join()

print("All order completed!!")
