from flask import Flask, jsonify
import pandas as pd
import os


app = Flask(__name__)


@app.route("/")
def home():

    file_path = os.path.join(
        os.path.dirname(__file__),
        "data",
        "payments.csv"
    )


    df = pd.read_csv(file_path)


    successful = df[df["status"] == "Success"]


    total_revenue = int(successful["amount"].sum())

    avg_transaction = float(successful["amount"].mean())

    success_rate = float((len(successful) / len(df)) * 100)


    return jsonify({

        "Project": "Payments Revenue Metrics",

        "Total Revenue": total_revenue,

        "Average Transaction Value": avg_transaction,

        "Transaction Success Rate": f"{success_rate}%"

    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000) 