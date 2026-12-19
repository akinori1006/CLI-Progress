import time,threading

def animation():
    i = 0
    lists = ["∴","∵"]
    dots = [".    ","..   ","...  ",".... ","....."]
    
    if globals().get("running_now") is None:
        print("[" + "\033[33mcaution\033[0m" + "]Insufficient information")
    if any(globals().get(name) is None for name in ["max_num","now_num"]):
        print("[" + "\033[33mcaution\033[0m" + "]Insufficient information")
    elif max_num == 0:
        print("[" + "\033[31mwarning\033[0m" + "]Division by zero")
    
    while True:
        if globals().get("running_now") is None:
            run_name = "Unknown"
        else:
            run_name = running_now
        if any(globals().get(name) is None for name in ["max_num","now_num"]):
            flag = False
        elif max_num == 0:
            flag = False
        else:
            flag = True
            max_progress_num = max_num
            now_progress_num = now_num
        
        i += 1
        n = i % int(len(lists))
        n2 = i % int(len(dots))
        if flag:
            par = int(now_progress_num / max_progress_num * 100)
        else:
            par = "--"
        
        print(f"[{lists[n]}]{run_name}{dots[n2]}{par}%     " , end= "\r" , flush=True)
        
        if stop_event.wait(0.5):
            print(f"[" + "\033[32mOK\033[0m" + f"]{run_name}...Done")
            break
        
thread_animation = threading.Thread(target=animation,daemon=True)
stop_event = threading.Event()

