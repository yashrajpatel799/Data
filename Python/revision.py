# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import pandas as pd

url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/automobileEDA.csv"
df = pd.read_csv(url)

# Save a local copy (optional)
df.to_csv("automobileEDA.csv", index=False)

# Proceed with your analysis
print(df.head())
# Step 2: Load the dataset
df = pd.read_csv("automobileEDA.csv")

# Step 3: Select features
X = df[['engine-size']]  # Independent variable
Y = df['price']          # Dependent variable

# Step 4: Create and train the model
lm = LinearRegression()
lm.fit(X, Y)

# Step 5: Predict prices
Yhat = lm.predict(X)

# Step 6: Output model parameters
print("Intercept (b0):", lm.intercept_)
print("Coefficient (b1):", lm.coef_[0])

# Step 7: Show predictions
print("First 5 predicted prices:", Yhat[:5])

# Step 8: Visualize the regression line
plt.figure(figsize=(8, 5))
plt.scatter(X, Y, color='blue', label='Actual Price')
plt.plot(X, Yhat, color='red', linewidth=2, label='Predicted Price')
plt.xlabel("Engine Size")
plt.ylabel("Price")
plt.title("Car Price Prediction: Engine Size vs Price")
plt.legend()
plt.grid(True)
plt.show()