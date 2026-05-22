#Syntax:
#plt.plot(x,y,color='color_name',linestyle='line_style',linewidth=value,marker='marker-symbol',label='label_name')

import matplotlib.pyplot as plt

months=[1,2,3,4]
sales=[1000,2000,1500,1200]

plt.title("Monthly Sales Data Report")
plt.plot(months,sales,color='blue',linestyle='--',linewidth=2,marker='o',label='2026 sales data')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.legend(loc='upper left' )
plt.grid(color='Grey',linewidth=1,linestyle=':')

plt.xlim(1,5)
plt.ylim(0,2200)

plt.xticks([1,2,3,4,5],['M1','M2','M3','M4','M5'])
plt.show()