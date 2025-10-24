from guizero import App, Box, Picture, Text

app = App(title="biasach", bg="lightblue", width=500, height=600)
box = Box(app, layout="grid")

picture3 = Picture(box, image="a.jpeg", width=150, height=250, grid=[0, 0, 1, 2])

picture1 = Picture(box, image="a.jpeg", width=150, height=250, grid=[1, 0])
picture2 = Picture(box, image="a.jpeg", width=150, height=250, grid=[1, 1])

Text(box, text="Author: Nguyen Nhat Anh", grid=[0, 2, 2, 1],
    color="black", font="Arial", size=16)

app.display()