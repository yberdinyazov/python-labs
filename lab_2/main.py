import sys
from stats import StationStats

def main():
    # python lab_2/main.py lab_1/text.txt
    city_stats = {}

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        for line in f:
            data = line.strip()
            data = data.split(";")
            city = data[0]
            temperature = float(data[1])
            if city not in city_stats:
                city_stats[city]=StationStats(temperature)
            else:
                city_stats[city].update(temperature)
    for key in sorted(city_stats):
        print(f"{key};{city_stats[key]}")
if __name__ == "__main__":
    main()
