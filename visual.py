import matplotlib.pyplot as plt 
import numpy as np
import pandas as pd
plt.plot([1,2,3],[6,2,9], label= '2x',color='red',marker='.',markersize=10,markeredgecolor='blue')
plt.title('our first',fontdict={'fontname':'comic sans MS','fontsize':50})
plt.legend()
plt.show() 