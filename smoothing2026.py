"""
スムージング処理(9pt荷重平均フィルタを適用)
作者：津田
作成日：2026/11/27, 12/
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import tkinter.filedialog as fd

#filename = fd.askopenfilename(title = 'Open file name :')
filename = input('ファイルパスを入力してください: ')
data_type = input('0 : integer, 1 : float : ')

matrix = input('Matrix : ')
slice_num = input('slice number : ')

fp = open(filename, 'rb')
if(int(data_type) == 0):
    fp.seek(int(os.path.getsize(filename) - 2 * int(matrix)**2 * int(slice_num)))
    ary = np.fromfile(fp, np.int16, count=-1)

#elif(int(data_type) == 1):
   # fp.seek(int(os.path.getsize(filename) - 4 * int(matrix)**2 * int(slice_num)))
  #  ary = np.fromfile(fp, np.float32, count=-1)
fp.close

#ary = np.reshape(ary, (int(slice_num), int(matrix), int(matrix)))
ary = np.reshape(ary, (int(matrix), int(matrix)))
plt.imshow(ary)
plt.show()

