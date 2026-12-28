import sys
from stats import StationStats

def main():
    # python lab_2/main.py lab_1/text.txt
    city_stats = {}

    with open(sys.argv[1], "rb") as f:
        for line in f:
            data = line.split(b";")
            city = data[0]
            temperature = int(data[1].replace(b".",b""))
            if city not in city_stats:
                city_stats[city]=StationStats(temperature)
            else:
                city_stats[city].update(temperature)
    for key in sorted(city_stats):
        print(f"{key.decode("utf-8")};{city_stats[key]}")
if __name__ == "__main__":
    main()
