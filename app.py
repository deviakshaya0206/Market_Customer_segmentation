from flask import Flask, render_template_string
import pandas as pd
import os

app = Flask(__name__)

@app.route('/')

def home():

    df = pd.read_csv('outputs/customer_segments.csv')

    base_img = "/static"

    html = f"""
    <html>
    <body>

    <h1>Customer Segmentation Dashboard</h1>

    <h2>Data</h2>
    {df.to_html(index=False)}

    <h2>Clustering</h2>
    <img src="{base_img}/clustering_scatter.png" width="600">

    <h2>Income</h2>
    <img src="{base_img}/bar_income.png" width="600">

    <h2>Spending</h2>
    <img src="{base_img}/bar_spending.png" width="600">

    <h2>Cluster Count</h2>
    <img src="{base_img}/bar_cluster_count.png" width="600">

    </body>
    </html>
    """

    return render_template_string(html)

if __name__ == "__main__":
    app.run(debug=True)