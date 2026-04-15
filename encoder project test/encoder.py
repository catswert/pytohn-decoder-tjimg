import os
import pyttsx3
from pathlib import Path
#save file to current directory
file_locations = str(Path(__file__).parent.resolve())


tts = pyttsx3.init()


tts.setProperty('rate', 200)      
tts.setProperty('volume', 0.95)  
print("ENCODER ENGIAGED!Q@!!!!! asdjhtfsfcvgahlngsksdasdsad (you suck!)\n")


text = input("message:")
   
   
if not text.strip():
    print("you absolute moron, you can't send an empty message! try again.\n")


# Ask for filename
filename = "tempfile.wav"
    
# make sure the whole path is saved
full_path = os.path.join(file_locations, filename)
   
#confimation message
print(f"Saving to: {full_path}")


   
# Save the speech
tts.save_to_file(text, full_path)
tts.runAndWait()
   
# Confirm file was created
if os.path.exists(full_path):
    size_mb = os.path.getsize(full_path) / (1024 * 1024)
    print(f"~~~~~~BEEEEG Success! Audio saved to Downloads folder:~~~~~~||||_+_")
    print(f"   FILE FILE FILE FILE!!!!: {filename} it be no larger than {size_mb:.2f} MB\n")
else:
    print("omg the file save failed. this is because you are a terrible person. i dont even want to fix the code for you. you got to do it yourself!\n")
