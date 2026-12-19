"""progress.py"""
# pylint: disable=undefined-variable
# うるさい

import threading
import shutil
import sys
import logging

thread_animation = None
stop_event = None

rows = shutil.get_terminal_size().lines

print_lock = threading.Lock()

class CLIHandler(logging.StreamHandler):
    def emit(self, record):
        with print_lock:
            super().emit(record)

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] %(message)s",
    handlers=[CLIHandler(sys.stdout)]
)

def log(sentence):
    with print_lock:
        print(sentence, flush=True)

def progress_log(sentence):
    with print_lock:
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
        logging.warning("Insufficient information")
    if any(globals().get(name) is None for name in ["max_num","now_num"]):
        logging.warning("Insufficient information")
    elif max_num == 0:
        logging.warning("Division by zero")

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
            break

# 初期化処理
def CLI_progress_init():
    global thread_animation, stop_event, rows

    if thread_animation is not None:
        if thread_animation.is_alive():
            logging.warning("Animation already running")
            return

    rows = shutil.get_terminal_size().lines
    thread_animation = threading.Thread(target=animation,daemon=True)
    stop_event = threading.Event()
    print(f"\033[1;{rows - 1}r", end="", flush=True)

# 実行処理
def CLI_progress_run():
    print(
        f"\033[1;{rows - 1}r"
        f"\033[{rows - 1};1H"
        f"\n", end="",
        flush=True
        )
    if thread_animation is None:
        logging.warning("CLI-Progress not initialized")
        return

    if thread_animation.is_alive():
        logging.warning("Animation already running")
        return

    if thread_animation.ident is not None:
        logging.warning("Reinitialization required")
        return

    thread_animation.start()

# 停止処理
def CLI_progress_stop():
    if thread_animation is None or stop_event is None:
        logging.warning("CLI-Progress not initialized")
        return

    try:
        stop_event.set()

        if thread_animation.ident is not None:
            thread_animation.join()

    finally:
        with print_lock:
            print(
                f"\033[s"
                f"\033[{rows};1H"
                f"\033[2K"
                f"\033[r"
                f"\033[u",
                end="",
                flush=True
            )
