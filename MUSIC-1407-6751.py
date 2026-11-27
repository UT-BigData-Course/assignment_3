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


if __name__ == "__main__":
    main()
