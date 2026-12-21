
# Project 02: Supervised Learning
# Example: Predict house prices using Linear Regression

from sklearn.linear_model import LinearRegression

# Training data
# X = House sizes (square feet)
# y = House prices (in lakhs)

X = [[500], [700], [900], [1100], [1300]]
y = [25, 35, 45, 55, 65]

# Create the machine learning model
model = LinearRegression()

# Train the model using historical data
model.fit(X, y)

# Predict the price of a new house
house_size = [[1000]]
predicted_price = model.predict(house_size)

print("Supervised Learning - House Price Prediction")
print("--------------------------------------------")
print("House size:", house_size[0][0], "sq. ft.")
print("Predicted price:", predicted_price[0], "lakhs")