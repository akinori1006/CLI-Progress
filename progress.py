"""progress.py"""

import threading,shutil

rows = shutil.get_terminal_size().lines

def log(sentence):
    print(sentence, flush=True)

def progress_log(sentence):
    print(
    f"\033[s"
    f"\033[{rows};1H"
    f"\033[2K"
    f"{sentence}"
    f"\033[u",
    end="",
    flush=True
    )

def animation():
    i = 0
    lists = ["∴","∵"]
    dots = [".    ","..   ","...  ",".... ","....."]

    if globals().get("running_now") is None:
        log("[" + "\033[33mcaution\033[0m" + "]Insufficient information")
    if any(globals().get(name) is None for name in ["max_num","now_num"]):
        log("[" + "\033[33mcaution\033[0m" + "]Insufficient information")
    elif max_num == 0:
        log("[" + "\033[31mwarning\033[0m" + "]Division by zero")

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

        progress_log(f"[{lists[n]}]{run_name}{dots[n2]}{par}%     ")

        if stop_event.wait(0.5):
            log("[" + "\033[32mOK\033[0m" + f"]{run_name}...Done")
            print("\033[r", end="", flush=True)
            break

def CLI_progress_init():
    global thread_animation, stop_event, rows

    rows = shutil.get_terminal_size().lines
    thread_animation = threading.Thread(target=animation,daemon=True)
    stop_event = threading.Event()
    print(f"\033[1;{rows - 1}r", end="", flush=True)

def CLI_progress_run():
    thread_animation.start()

def CLI_progress_stop():
    try:
        stop_event.set()
        thread_animation.join()
    finally:
        print("\033[r", end="", flush=True)
        print(f"\033[{rows};1H\033[2K", end="", flush=True)
