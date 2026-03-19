from PIL import Image
from tkinter.filedialog import *

file_path=askopenfilename()
img=Image.open(file_path)
myheight,mywidt=img.size

img=img.resize((myheight,mywidt),Image.Resampling.LANCZOS)
save_path=asksaveasfilename()
img.save(save_path+"compressed.jpg",quality=30,optimize=True)