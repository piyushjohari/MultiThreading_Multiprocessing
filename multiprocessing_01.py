from multiprocessing import Process
import time

def take_order(name):
        print(f"Taken order for #{name}")
        time.sleep(2)
        print(f"Completed order for #{name}")
        
if __name__ == "__main__":
    chai_maker = [
        Process(target=take_order, args=(f"chai #{i}",))
        for i in range(4)
    ]
    
    for p in chai_maker:
        p.start()
    
    for p in chai_maker:
        p.join()

    print("All chai Ready!!")        

