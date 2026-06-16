from database import mobiles

def get_recommendations(filters):

    results = mobiles.find()

    recommendations = []

    for phone in results:

        try:

            price = int(
                str(phone.get("Launched Price", "0"))
                .replace("INR", "")
                .replace(",", "")
                .strip()
            )

            battery = int(
                str(phone.get("Battery Capacity", "0"))
                .replace("mAh", "")
                .replace(",", "")
                .strip()
            )

            back_camera = str(
                phone.get("Back Camera", "0")
            )

            camera_mp = int(
                ''.join(filter(str.isdigit, back_camera[:4]))
            )

            ram = int(
                ''.join(filter(str.isdigit,
                phone.get("RAM","0")))
            )

        except:
            continue

        if filters.get("budget"):

            if price > int(filters["budget"]):
                continue

        if filters.get("battery"):

            if battery < int(filters["battery"]):
                continue

        if filters.get("camera"):

            if camera_mp < int(filters["camera"]):
                continue

        recommendations.append({

            "brand":
            phone.get("Company Name"),

            "model":
            phone.get("Model Name"),

            "price":
            price,

            "battery":
            battery,

            "camera":
            camera_mp,

            "ram":
            ram

        })

    return recommendations