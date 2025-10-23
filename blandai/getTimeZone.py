def TimeZone(country):
    country_timezone = {
        "Bolivia": "America/La_Paz",
        "Iraq": "Asia/Baghdad",
        "Nigeria": "Africa/Lagos",
        "Mexico": "Mexico/General",
        "Japan": "Asia/Tokyo",
        "Malaysia": "Asia/Kuching",
        "Peru": "America/Lima",
        "United States": "America/New_York",
        "Colombia": "America/Bogota",
        "Italy": "Europe/Rome",
        "Burma(Myanmar)": "Asia/Rangoon",
        "Burundi": "Africa/Bujumbura",
        "Hungary": "Europe/Budapest",
        "Israel": "Asia/Jerusalem",
        "UnitedStates": "America/New_York",
        "Poland": "Europe/Warsaw",
        "Bangladesh": "Asia/Dhaka",
        "Mongolia": "Asia/Ulaanbaatar",
        "Germany": "Europe/Berlin",
        "United Kingdom": "Europe/London",
        "Australia": "Australia/Sydney",
        "Austria": "Europe/Vienna",
        "Indonesia": "Asia/Jakarta",
        "Pakistan": "Asia/Karachi",
    }
    try:
        timezone = country_timezone[country]
        return timezone
    except KeyError:
        return "Country not found in the dictionary"
