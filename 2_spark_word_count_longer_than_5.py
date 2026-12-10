if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: wordcount <input folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("python-word-count")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("hdfs://" + sys.argv[1])

    all_words = text_file.flatMap(lambda line: line.split(" ")) \
        .map(lambda word: (word, 1)) \
        .reduceByKey(lambda a, b: a + b)

    all_words.cache()

    counts = all_words.filter(lambda x: len(x[0]) > 5)

    list = counts.takeOrdered(40, key=lambda x: -x[1])
    print("---------------------------------------")
    print(*list, sep="\n")
    print("---------------------------------------")

    print("Total distinct words:", all_words.count())