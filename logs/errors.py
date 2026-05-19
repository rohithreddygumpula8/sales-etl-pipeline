try:
    df = pd.read_csv("../data/raw/orders.csv")
except Exception as e:
    print(e)