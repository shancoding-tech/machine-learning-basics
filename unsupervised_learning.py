
# Project 02: Unsupervised Learning
# Example: Customer Segmentation using K-Means

from sklearn.cluster import KMeans

# Customer data
# Annual spending (₹ thousands), monthly visits

X = [
    [10, 2],
    [12, 3],
    [80, 15],
    [85, 16],
    [45, 8]
]

# Create the K-Means model
model = KMeans(n_clusters=3, random_state=42, n_init=10)

# Train the model
model.fit(X)

# Get customer groups
groups = model.labels_

# Display results
print("Unsupervised Learning - Customer Segmentation")
print("---------------------------------------------")

for i, group in enumerate(groups):
    print(f"Customer {chr(65 + i)} belongs to Group {group}")
    
# Display cluster centres
print("\nCluster Centres:")
print(model.cluster_centers_)