def dynamic_threshold(city):

    city = city.lower()

    if city == "mumbai":
        return 65   # coastal → storms common

    elif city == "pune":
        return 70   # moderate

    elif city == "nashik":
        return 75   # inland → stricter

    return 70