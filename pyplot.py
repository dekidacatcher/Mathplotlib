import matplotlib.pyplot as plt

x=['Sun','Mon','Tues','Wed','Thu','Fri','Sat']
y=[10,15,7,20,12,19,17]

plt.plot(x,y)
plt.title('Bakery Sales This Week')
plt.xlabel('Days of the week')
plt.ylabel('Sales during the week')

plt.show()