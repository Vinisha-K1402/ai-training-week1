
import matplotlib.pyplot as plt

# Sample data
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 200, 250]

# Create bar chart
plt.bar(months, sales, color="skyblue")

plt.title("Monthly Sales Chart")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.savefig("sales_chart.png")
plt.show()
