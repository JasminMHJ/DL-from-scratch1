# coding: utf-8
import os, matplotlib.pyplot as plt
from matplotlib.image import imread

img = imread('cactus.png')
    #os.path.dirname(cactus.png)
            # + '/../dataset/cactus.png') # 이미지 읽어오기
plt.imshow(img)

plt.show()