import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import random

# --- Dataset 1 E-Commerce Sales Performance ---
sales_data = {
    'Date' pd.date_range(start='2025-01-01', periods=100, freq='D'),
    'Product_Category' [random.choice(['Electronics', 'Apparel', 'Home & Kitchen', 'Beauty']) for _ in range(100)],
    'Revenue' [random.uniform(500, 5000) for _ in range(100)],
    'Units_Sold' [random.randint(5, 50) for _ in range(100)],
    'Customer_Rating' [random.uniform(1, 5) for _ in range(100)],
    'Discount_Applied' [random.choice([True, False]) for _ in range(100)]
}
df_sales = pd.DataFrame(sales_data)

# --- Dataset 2 Employee Productivity Metrics ---
emp_data = {
    'Employee_ID' range(101, 121),
    'Department' [random.choice(['Engineering', 'Marketing', 'Sales', 'HR']) for _ in range(20)],
    'Years_Exp' [random.randint(1, 15) for _ in range(20)],
    'Projects_Completed' [random.randint(1, 10) for _ in range(20)],
    'Salary_K' [random.randint(50, 120) for _ in range(20)]
}
df_emp = pd.DataFrame(emp_data)

print(Datasets generated successfully!)