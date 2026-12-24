import pygame
import time
clicks = 0
secondsstill = int(input("How many seconds?"))
seconds = secondsstill
print("get ready in 5 seconds and click on the box after the mouse stops loading")
time.sleep(5)
while seconds >= 0.001:
    ev = pygame.event.get()
    for event in ev:
        if event.type == pygame.MOUSEBUTTONUP:
            clicks = clicks+1
    seconds = seconds-0.001
    time.sleep(0.001)
print(clicks/secondsstill)
