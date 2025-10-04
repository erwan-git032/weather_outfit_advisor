def recommander_tenue(temperature, description):
    recommandation = ""

    if 'pluie' in description.lower() or 'averses' in description.lower():
        recommandation += "Il pleut aujourd’hui 🌧️. Pense à prendre un parapluie ou un imperméable pour rester au sec. "
    elif 'neige' in description.lower():
        recommandation += "Il neige ❄️ ! Garde-toi bien au chaud avec un manteau épais, des gants et un bonnet. "

    if temperature >= 35:
        recommandation += "Chaleur écrasante 🔥 ! Porte des vêtements ultra-légers et n’oublie pas de bien t’hydrater. "
    elif temperature >= 28:
        recommandation += "Journée très chaude ☀️ : un t-shirt léger et des vêtements respirants feront l’affaire. "
    elif temperature >= 20:
        recommandation += "Temps agréable 🌤️ : un t-shirt ou une chemise légère, c’est parfait. "
    elif temperature >= 10:
        recommandation += "Il fait un peu frais 🍂 : pense à prendre un pull ou une petite veste. "
    else:
        recommandation += "Il fait vraiment froid 🥶 : manteau chaud, écharpe et gants indispensables ! "

    return recommandation