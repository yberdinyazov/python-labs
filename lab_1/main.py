import sys
import math



def main():
    # python lab_1/main.py lab_1/text.txt
    city_stats = {}
    try:
        with open(sys.argv[1], "rb") as f:
            for line in f:
                data = line.strip()
                data = data.split(b";")
                city = data[0]
                temperature = float(data[1])
                if city not in city_stats:
                    city_stats[city] = [temperature, temperature, temperature, 1]
                else:
                    if city_stats[city][0] > temperature:
                        city_stats[city][0] = temperature
                    elif city_stats[city][1] < temperature:
                        city_stats[city][1] = temperature
                    city_stats[city][3] += 1
                    city_stats[city][2] += temperature
            city_stats = {k.decode("utf-8"): v for k, v in city_stats.items()}
        for key in sorted(city_stats):
            average_city_value = city_stats[key][2] / city_stats[key][3]
            mean = math.floor(10 * average_city_value + 0.5) / 10

            print(
                f"{key};{city_stats[key][0]:.1f};{mean:.1f};{ city_stats[key][1]:.1f}"
            )
    except:
        print("ERROR  ")


if __name__ == "__main__":
    main()
