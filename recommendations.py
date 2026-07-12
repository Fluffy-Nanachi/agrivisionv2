"""
==========================================================
AgriVision AI
Recommendation Module
Version 2.0
==========================================================
"""

# ==========================================================
# DISEASE RECOMMENDATIONS
# ==========================================================

RECOMMENDATIONS = {

    "Bacterial Leaf Blight": {
        "risk": "High",
        "short": "Remove infected leaves and improve field drainage.",
        "full": """
• Remove infected leaves immediately.
• Improve field drainage.
• Avoid excessive nitrogen fertilizer.
• Use resistant rice varieties.
• Monitor the field regularly.
• Practice proper field sanitation.
"""
    },

    "Brown Spot": {
        "risk": "Moderate",
        "short": "Improve soil fertility using organic compost.",
        "full": """
• Improve soil fertility using organic compost.
• Apply balanced nutrients.
• Use healthy certified seeds.
• Remove infected crop residues.
• Maintain proper irrigation.
• Monitor the field weekly.
"""
    },

    "Healthy": {
        "risk": "Low",
        "short": "Continue current farming practices.",
        "full": """
• Continue proper irrigation.
• Maintain balanced fertilization.
• Continue regular crop monitoring.
• Remove weeds regularly.
• Preserve beneficial insects.
• Keep field sanitation.
"""
    },

    "Leaf Blast": {
        "risk": "High",
        "short": "Remove infected leaves and improve spacing.",
        "full": """
• Remove infected leaves.
• Improve field ventilation.
• Avoid excessive nitrogen.
• Plant resistant rice varieties.
• Monitor during humid weather.
• Practice field sanitation.
"""
    },

    "Leaf Scald": {
        "risk": "Moderate",
        "short": "Improve airflow and reduce moisture.",
        "full": """
• Improve airflow.
• Reduce excessive moisture.
• Remove infected debris.
• Maintain balanced fertilization.
• Practice crop rotation.
• Monitor disease spread.
"""
    },

    "Narrow Brown Spot": {
        "risk": "Moderate",
        "short": "Improve soil nutrients and monitor crops.",
        "full": """
• Improve soil fertility.
• Maintain potassium balance.
• Remove infected residues.
• Avoid water stress.
• Monitor crop health.
• Use healthy seeds.
"""
    },

    "Neck Blast": {
        "risk": "High",
        "short": "Reduce nitrogen fertilizer and improve spacing.",
        "full": """
• Remove infected panicles.
• Reduce nitrogen fertilizer.
• Improve drainage.
• Increase plant spacing.
• Use resistant varieties.
• Monitor flowering stage.
"""
    },

    "Rice Hispa": {
        "risk": "Moderate",
        "short": "Encourage natural predators.",
        "full": """
• Remove damaged leaves.
• Handpick insects when possible.
• Encourage natural predators.
• Avoid unnecessary pesticides.
• Maintain clean surroundings.
• Monitor infestation weekly.
"""
    },

    "Sheath Blight": {
        "risk": "High",
        "short": "Reduce overcrowding and improve drainage.",
        "full": """
• Reduce overcrowding.
• Improve drainage.
• Remove infected plants.
• Practice crop rotation.
• Improve field ventilation.
• Monitor humidity.
"""
    },

    "Tungro": {
        "risk": "Very High",
        "short": "Remove infected plants immediately.",
        "full": """
• Remove infected plants.
• Control weeds.
• Use resistant rice varieties.
• Synchronize planting.
• Control insect vectors.
• Maintain field sanitation.
"""
    }

}

# ==========================================================
# GET FULL RECOMMENDATION
# ==========================================================

def get_recommendation(disease):

    if disease not in RECOMMENDATIONS:

        return (
            "• Continue monitoring crop health.\n"
            "• Consult your local agricultural office."
        )

    return RECOMMENDATIONS[disease]["full"]


# ==========================================================
# GET SHORT RECOMMENDATION
# ==========================================================

def get_short_recommendation(disease):

    if disease not in RECOMMENDATIONS:

        return "Continue monitoring crop health."

    return RECOMMENDATIONS[disease]["short"]


# ==========================================================
# GET RISK LEVEL
# ==========================================================

def get_risk_level(disease):

    if disease not in RECOMMENDATIONS:

        return "Unknown"

    return RECOMMENDATIONS[disease]["risk"]


# ==========================================================
# GET ALL DISEASES
# ==========================================================

def get_supported_diseases():

    return sorted(

        RECOMMENDATIONS.keys()

    )


# ==========================================================
# CHECK DISEASE
# ==========================================================

def is_supported(disease):

    return disease in RECOMMENDATIONS


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print()

    print("Supported Diseases")

    print("---------------------------")

    for disease in get_supported_diseases():

        print(disease)

        print("Risk :", get_risk_level(disease))

        print("Short:", get_short_recommendation(disease))

        print()