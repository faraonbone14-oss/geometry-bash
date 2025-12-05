#pgzero

WIDTH = 650
HEIGHT = 450
background = Actor("background")
play = Actor("play",(300,200))
store = Actor("tienda")

def draw():
    background.draw()
    play.draw()
    store.draw()
