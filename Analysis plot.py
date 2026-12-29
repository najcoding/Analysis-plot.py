import seaborn as sns
import matplotlib.pyplot as plt
# Sample data
x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 5]
# Create regression plot
sns.regplot(x=x, y=y, ci=95, marker='o', color='blue')
plt.show()
