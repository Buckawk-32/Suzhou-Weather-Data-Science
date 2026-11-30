from dataFetcher import DataFetcher

client = DataFetcher(
    1,
    {
        "FlightAPI" : "20e2f0b2ad8b73304eed90f4fffba6dc",
    },
    "../logs/test.txt",
    "../logs/csvTest.csv"
)

print(client.toString())

