import tkinter
from tkinter import *
from tkinter import filedialog
import fitz
from PIL import Image, ImageTk



root=Tk()
root.geometry("800x600")
root.title("BASIC READER")
canvas=tkinter.Canvas(root,bg="white")
canvas.pack(fill="both",expand=True)
doc= None
current_page=0
img_tk=None


zoom_min=0.4
zoom_max=3.0
zoom_step=0.2

zoom=1

offset_x=0
offset_y=0
last_mouse_x=0
last_mouse_y=0

drag_data={"x":0,"y":0}

image_label=tkinter.Label(root)
image_label.pack()

zoom_label=tkinter.Label(root,text=f"Zoom:{zoom}",font=('arial',12))
zoom_label.pack(pady=5)

zoom_label.config(text=f"Zoom:{round(zoom,1)}")





def Open_file():
    global doc,current_page
    file_path=filedialog.askopenfilename(filetypes=[("PDF files","*.pdf")])
    if not file_path:
        return
    doc = fitz.open(file_path)
    current_page=0
    show_page()

def show_page():
    global img_tk
    if doc is None:
        return
    page=doc[current_page]
    mat=fitz.Matrix(zoom,zoom)
    pix=page.get_pixmap(matrix=mat)
    img=Image.frombytes("RGB",[pix.width,pix.height], pix.samples)
    img_tk = ImageTk.PhotoImage(img)
    zoom_label.config(text=f"Zoom:{round(zoom, 1)}")

    canvas.delete("all")
    canvas.create_image(offset_x,offset_y,anchor="nw",image=img_tk)


def track_mouse(event):
    global last_mouse_x,last_mouse_y
    last_mouse_x=event.x
    last_mouse_y=event.y
canvas.bind("<Motion>",track_mouse)

def zoom_mouse(event):
    global zoom

    if event.delta>0:
        front_zoom()
    else:
        back_zoom()
canvas.bind("<MouseWheel>",zoom_mouse)

def next_page(event=None):
    global current_page
    if doc and current_page< len(doc)-1:
        current_page+=1
        show_page()

def prev_page(event=None):
    global current_page
    if doc and current_page>0:
        current_page-=1
        show_page()
def back_zoom(event=None):
    global zoom,zoom_max,offset_x,offset_y
    if zoom>zoom_min:
        old_zoom=zoom
        zoom-=zoom_step
        scale=zoom/old_zoom
        offset_x=last_mouse_x-(last_mouse_x-offset_x)*scale
        offset_y = last_mouse_y - (last_mouse_y - offset_y)*scale
        show_page()

def front_zoom(event=None):
    global zoom,zoom_min,offset_x,offset_y
    if zoom<zoom_max:
        old_zoom=zoom
        zoom+=zoom_step
        scale=zoom/old_zoom
        offset_x=last_mouse_x-(last_mouse_x-offset_x)*scale
        offset_y = last_mouse_y - (last_mouse_y - offset_y)*scale
        show_page()

def zoom_in_key(event):
    front_zoom()
def zoom_out_key(event):
    back_zoom()

def start_drag(event):
    drag_data["x"]=event.x
    drag_data["y"]=event.y

def drag(event):
    global offset_x,offset_y

    dx=event.x-drag_data["x"]
    dy=event.y-drag_data["y"]
    offset_x+=dx
    offset_y+=dy
    drag_data["x"]=event.x
    drag_data["y"]=event.y
    show_page()


canvas.bind("<Button-1>",start_drag)
canvas.bind("<B1-Motion>",drag)

root.bind("<o>",Open_file)

root.bind("<Control-plus>",zoom_in_key)
root.bind("<Control-minus>",zoom_out_key)

root.bind("<KeyPress-equal>",zoom_in_key)
root.bind("<KeyPress-minus>",zoom_out_key)

root.bind("<Right>",next_page)
root.bind("<Left>",prev_page)

btn_open=Button(root,text="open file",command=Open_file,bg="green",font=("arial",20),fg="black")
btn_open.pack()

btn_prev=Button(root,text="Previous page",command=prev_page,bg="green",font=("arial",20),fg="orange")
btn_prev.pack(side="left")

btn_next=Button(root,text="Next page",command=next_page ,bg="green",font=("arial",20),fg="blue")
btn_next.pack(side="right")

root.mainloop()
