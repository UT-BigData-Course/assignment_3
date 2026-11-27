from pyspark.sql import SparkSession
from pyspark.sql import functions as sf
# Sina Shariati 3780482
# Ashakn Nikjouyan 3195716


def main():
    spark = SparkSession.builder.appName("assignment_3").getOrCreate()
    products = spark.read.json("/data/doina/Amazon/meta_Musical_Instruments.json.gz")

    normalized = products.select(
        "*", sf.explode("related.also_bought").alias("bought_with")
    )

    highest_count_row = (
        normalized.groupBy("bought_with")
        .count()
        .agg(
            sf.max_by("bought_with", "count").alias("bought_with"),
        )
        .first()
    )

    highest = products.filter(products.asin == highest_count_row.bought_with).first()

    print(highest)

    # I also checked amazon with the asin (B0002E1G5C) it seems like this is the product: https://www.amazon.com/DAddario-Accessories-Pro-Winder-Guitar-String/dp/B0002E1G5C/ref=sr_1_1?crid=7KSSJKTJJJBR&dib=eyJ2IjoiMSJ9.6hKP7pMxchPklS5oohARZQ.fYawlO_Yzn-0pZTlGxStaFJnt3XnTxeds2p3jG_9Hec&dib_tag=se&keywords=b0002e1g5c&nsdOptOutParam=true&qid=1795808769&sprefix=B0002E1G5C%2Caps%2C216&sr=8-1&th=1
    # It seems like a guitar tunning tool!


if __name__ == "__main__":
    main()
