
CROP_INFO = {

    "rice": {
        "description": "Rice is a major food crop grown in warm and humid conditions.",
        "soil": "Clayey or loamy soil",
        "season": "Kharif",
        "water": "High water requirement",
        "tips": "Maintain suitable soil moisture and monitor weeds."
    },

    "maize": {
        "description": "Maize is a cereal crop used for food and animal feed.",
        "soil": "Well-drained loamy soil",
        "season": "Kharif and Rabi",
        "water": "Moderate water requirement",
        "tips": "Provide proper drainage and timely irrigation."
    },

    "chickpea": {
        "description": "Chickpea is a protein-rich pulse crop.",
        "soil": "Well-drained loamy soil",
        "season": "Rabi",
        "water": "Low to moderate water requirement",
        "tips": "Avoid waterlogging."
    },

    "kidneybeans": {
        "description": "Kidney beans are protein-rich legumes.",
        "soil": "Well-drained loamy soil",
        "season": "Kharif",
        "water": "Moderate water requirement",
        "tips": "Maintain proper soil drainage."
    },

    "pigeonpeas": {
        "description": "Pigeon pea is a drought-tolerant pulse crop.",
        "soil": "Well-drained sandy loam",
        "season": "Kharif",
        "water": "Moderate water requirement",
        "tips": "Avoid excessive irrigation."
    },

    "mothbeans": {
        "description": "Moth bean is a drought-resistant pulse crop.",
        "soil": "Sandy soil",
        "season": "Kharif",
        "water": "Low water requirement",
        "tips": "Suitable drainage and weed management are important."
    },

    "mungbean": {
        "description": "Mung bean is a nutritious pulse crop.",
        "soil": "Well-drained loamy soil",
        "season": "Kharif and Summer",
        "water": "Moderate water requirement",
        "tips": "Avoid excess water and monitor pests."
    },

    "blackgram": {
        "description": "Black gram is an important pulse crop.",
        "soil": "Loamy soil",
        "season": "Kharif and Rabi",
        "water": "Moderate water requirement",
        "tips": "Avoid waterlogging."
    },

    "lentil": {
        "description": "Lentil is a protein-rich winter pulse crop.",
        "soil": "Well-drained loamy soil",
        "season": "Rabi",
        "water": "Low water requirement",
        "tips": "Avoid excessive irrigation."
    },

    "pomegranate": {
        "description": "Pomegranate is a fruit crop grown in warm climates.",
        "soil": "Well-drained sandy loam",
        "season": "Multiple planting seasons",
        "water": "Moderate water requirement",
        "tips": "Maintain suitable moisture and prune regularly."
    },

    "banana": {
        "description": "Banana is a tropical fruit crop.",
        "soil": "Rich, well-drained loamy soil",
        "season": "Year-round in suitable climates",
        "water": "High water requirement",
        "tips": "Maintain consistent moisture and nutrient supply."
    },

    "mango": {
        "description": "Mango is an important tropical fruit crop.",
        "soil": "Well-drained loamy soil",
        "season": "Planting depends on local climate",
        "water": "Moderate water requirement",
        "tips": "Provide drainage and suitable pruning."
    },

    "grapes": {
        "description": "Grapes are cultivated as a fruit and commercial crop.",
        "soil": "Well-drained sandy loam",
        "season": "Depends on region",
        "water": "Moderate water requirement",
        "tips": "Use proper pruning and trellis management."
    },

    "watermelon": {
        "description": "Watermelon is a warm-season fruit crop.",
        "soil": "Sandy loam soil",
        "season": "Summer",
        "water": "Moderate water requirement",
        "tips": "Avoid waterlogging and maintain soil moisture."
    },

    "muskmelon": {
        "description": "Muskmelon is a warm-season fruit crop.",
        "soil": "Well-drained sandy loam",
        "season": "Summer",
        "water": "Moderate water requirement",
        "tips": "Provide suitable drainage."
    },

    "apple": {
        "description": "Apple is a temperate fruit crop.",
        "soil": "Well-drained loamy soil",
        "season": "Regional planting season",
        "water": "Moderate water requirement",
        "tips": "Choose varieties suitable for the local climate."
    },

    "orange": {
        "description": "Orange is a citrus fruit crop.",
        "soil": "Well-drained loamy soil",
        "season": "Regional planting season",
        "water": "Moderate water requirement",
        "tips": "Avoid waterlogging and maintain nutrient balance."
    },

    "papaya": {
        "description": "Papaya is a tropical fruit crop.",
        "soil": "Well-drained sandy loam",
        "season": "Year-round in suitable climates",
        "water": "Moderate water requirement",
        "tips": "Avoid stagnant water around roots."
    },

    "coconut": {
        "description": "Coconut is a tropical plantation crop.",
        "soil": "Well-drained sandy loam",
        "season": "Suitable local planting season",
        "water": "Moderate to high water requirement",
        "tips": "Maintain moisture and organic matter."
    },

    "cotton": {
        "description": "Cotton is an important fibre crop.",
        "soil": "Black soil and well-drained loamy soil",
        "season": "Kharif",
        "water": "Moderate water requirement",
        "tips": "Monitor pests and avoid excess irrigation."
    },

    "jute": {
        "description": "Jute is a natural fibre crop.",
        "soil": "Alluvial loamy soil",
        "season": "Kharif",
        "water": "High moisture requirement",
        "tips": "Maintain suitable moisture during growth."
    },

    "coffee": {
        "description": "Coffee is a plantation crop grown in suitable tropical highland regions.",
        "soil": "Rich, well-drained acidic soil",
        "season": "Depends on region",
        "water": "Regular moisture requirement",
        "tips": "Provide suitable shade and drainage."
    }
}


def get_crop_info(crop_name):

    crop_name = crop_name.lower().strip()

    return CROP_INFO.get(
        crop_name,
        {
            "description": "Crop information unavailable.",
            "soil": "Unknown",
            "season": "Unknown",
            "water": "Unknown",
            "tips": "Consult a local agricultural expert."
        }
    )


if __name__ == "__main__":

    crop = "rice"

    information = get_crop_info(crop)

    print("\nAGROSMART CROP INFORMATION")

    for key, value in information.items():
        print(f"{key.title()}: {value}")
