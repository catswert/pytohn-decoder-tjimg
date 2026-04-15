import os
import tkinter as tk
import winsound

#file find
base_dir = os.path.dirname(os.path.abspath(__file__))

# Define paths for the audio and text files
wav_path = os.path.join(base_dir, "tempfile.wav")
text_path = os.path.join(base_dir, "typed.txt")

# Play the audio file if it exists
if os.path.exists(wav_path):
    winsound.PlaySound(
        wav_path,
        winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP
    )
    #if it cant be found, print error message
else:
    print("Could not find tempfile.wav")
    print("Expected location:", wav_path)

def save_text():
    text = entry.get()

#opens the text file and writes the typed text to it if it exists, if not it creates a new one and writes to it
    with open(text_path, "w", encoding="utf-8") as f:
        f.write(text)

#sound stops so the fiole can be deleted, then the file is deleted, then the window is closed
    winsound.PlaySound(None, winsound.SND_ASYNC)

    if os.path.exists(wav_path):
        try:
            os.remove(wav_path)
        except Exception as e:
            print(f"Could not delete audio file: {e}")

    root.destroy()


# Create the GUI and other things 
root = tk.Tk()
root.title("hbjdfkgluyusahkgdjhslkfmadslfjsdi;lfjds;lghsed;ljflsd;fjkksldg")


label = tk.Label(root, text="decoding is left as an exercise for the reader")
label.pack(pady=50)

frame = tk.Frame(root)
frame.pack(pady=50)

entry = tk.Entry(frame, width=40)
entry.pack(side="left")

button = tk.Button(frame, text="i think i typed it right...", command=save_text)
button.pack(side="left", padx=50)

#make it not do something dumb when closed
def on_close():
    winsound.PlaySound(None, winsound.SND_ASYNC)
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()