import pandas as pd


# Load payment data

df = pd.read_csv("data/payments.csv")


print("Payment Data")
print(df)



# Total Revenue

successful = df[df["status"]=="Success"]

total_revenue = successful["amount"].sum()

print("\nTotal Revenue:")
print(total_revenue)



# Average Transaction Value

avg_transaction = successful["amount"].mean()

print("\nAverage Transaction Value:")
print(avg_transaction)



# Success Rate

success_rate = (
    len(successful) / len(df)
) * 100


print("\nTransaction Success Rate:")
print(success_rate,"%")



# Customer Revenue

customer_revenue = (
    successful
    .groupby("user_id")["amount"]
    .sum()
)


print("\nCustomer Revenue:")
print(customer_revenue) 