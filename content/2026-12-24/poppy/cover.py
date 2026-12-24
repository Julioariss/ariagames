
import subprocess,numpy as np,re
src=open('build.py').read(); i=src.index("beats=["); exec(src[:i])
im=load('n2.mp4',8.6,.1)[0]; fr=cam(im,0,2,.9,.9,0)
t=ttxt([('ONE FLOWER.',300,(255,255,255),(255,225,240)),('JUST ONE.',330,(255,240,120),(255,190,20))],maxw=1040)
put(fr,t,W/2,1400); cv2.imwrite('cover.jpg',fr,[1,94])
