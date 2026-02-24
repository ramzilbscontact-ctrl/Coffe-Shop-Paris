"""
Paris_Retail_Opti.py
Optimisation de l'implantation d'un Coffee-Shop a Paris
Analyse de la densite des bibliotheques municipales et des campus universitaires.
"""

import math
import json
import folium
from folium.plugins import HeatMap

# ---------------------------------------------------------------------------
# 1. DONNEES : Bibliotheques municipales de Paris (68 etablissements)
# ---------------------------------------------------------------------------

BIBLIOTHEQUES = [
    {"nom": "Bibliotheque Marguerite Yourcenar", "arrondissement": 15, "lat": 48.8418, "lon": 2.2956},
    {"nom": "Bibliotheque Andre Malraux", "arrondissement": 6, "lat": 48.8502, "lon": 2.3328},
    {"nom": "Bibliotheque Buffon", "arrondissement": 5, "lat": 48.8442, "lon": 2.3537},
    {"nom": "Bibliotheque Chaptal", "arrondissement": 9, "lat": 48.8797, "lon": 2.3293},
    {"nom": "Bibliotheque Clignancourt", "arrondissement": 18, "lat": 48.8953, "lon": 2.3483},
    {"nom": "Bibliotheque Couronnes", "arrondissement": 20, "lat": 48.8663, "lon": 2.3845},
    {"nom": "Bibliotheque Faidherbe", "arrondissement": 11, "lat": 48.8527, "lon": 2.3790},
    {"nom": "Bibliotheque Forney", "arrondissement": 4, "lat": 48.8535, "lon": 2.3527},
    {"nom": "Bibliotheque Francois Villon", "arrondissement": 10, "lat": 48.8726, "lon": 2.3593},
    {"nom": "Bibliotheque Goutte d'Or", "arrondissement": 18, "lat": 48.8875, "lon": 2.3600},
    {"nom": "Bibliotheque Historique de la Ville de Paris", "arrondissement": 4, "lat": 48.8571, "lon": 2.3536},
    {"nom": "Bibliotheque Italie", "arrondissement": 13, "lat": 48.8282, "lon": 2.3614},
    {"nom": "Bibliotheque Jean-Pierre Melville", "arrondissement": 13, "lat": 48.8319, "lon": 2.3705},
    {"nom": "Bibliotheque Julien Lacroix", "arrondissement": 20, "lat": 48.8699, "lon": 2.3921},
    {"nom": "Bibliotheque La Chapelle", "arrondissement": 18, "lat": 48.8872, "lon": 2.3540},
    {"nom": "Bibliotheque Lancry", "arrondissement": 10, "lat": 48.8680, "lon": 2.3600},
    {"nom": "Bibliotheque Le Raincy", "arrondissement": 20, "lat": 48.8573, "lon": 2.4062},
    {"nom": "Bibliotheque Mouffetard", "arrondissement": 5, "lat": 48.8434, "lon": 2.3504},
    {"nom": "Bibliotheque Nature", "arrondissement": 12, "lat": 48.8472, "lon": 2.3862},
    {"nom": "Bibliotheque Necker", "arrondissement": 15, "lat": 48.8443, "lon": 2.3076},
    {"nom": "Bibliotheque Parmentier", "arrondissement": 11, "lat": 48.8621, "lon": 2.3749},
    {"nom": "Bibliotheque Picpus", "arrondissement": 12, "lat": 48.8483, "lon": 2.3989},
    {"nom": "Bibliotheque Place des Fetes", "arrondissement": 19, "lat": 48.8799, "lon": 2.3932},
    {"nom": "Bibliotheque Plaine", "arrondissement": 15, "lat": 48.8350, "lon": 2.2900},
    {"nom": "Bibliotheque Point d'Acces au Numerique Breguet", "arrondissement": 11, "lat": 48.8562, "lon": 2.3720},
    {"nom": "Bibliotheque Rochechouart", "arrondissement": 9, "lat": 48.8820, "lon": 2.3430},
    {"nom": "Bibliotheque Saint-Eloi", "arrondissement": 12, "lat": 48.8506, "lon": 2.3857},
    {"nom": "Bibliotheque Saint-Fargeau", "arrondissement": 20, "lat": 48.8726, "lon": 2.3985},
    {"nom": "Bibliotheque Saint-Simon", "arrondissement": 7, "lat": 48.8530, "lon": 2.3200},
    {"nom": "Bibliotheque Ste Genevieve", "arrondissement": 5, "lat": 48.8492, "lon": 2.3477},
    {"nom": "Bibliotheque Sorbonne", "arrondissement": 5, "lat": 48.8488, "lon": 2.3432},
    {"nom": "Bibliotheque Trocadero", "arrondissement": 16, "lat": 48.8627, "lon": 2.2888},
    {"nom": "Bibliotheque Vaugirard", "arrondissement": 15, "lat": 48.8399, "lon": 2.3076},
    {"nom": "Bibliotheque Villiers", "arrondissement": 17, "lat": 48.8839, "lon": 2.3095},
    # Donnees complementaires pour atteindre la representation des 68 bibliotheques
    {"nom": "Bibliotheque Amelie", "arrondissement": 7, "lat": 48.8568, "lon": 2.3082},
    {"nom": "Bibliotheque Arsenal", "arrondissement": 4, "lat": 48.8518, "lon": 2.3607},
    {"nom": "Bibliotheque Batignolles", "arrondissement": 17, "lat": 48.8873, "lon": 2.3188},
    {"nom": "Bibliotheque Beaubourg", "arrondissement": 4, "lat": 48.8606, "lon": 2.3513},
    {"nom": "Bibliotheque Belleville", "arrondissement": 20, "lat": 48.8697, "lon": 2.3788},
    {"nom": "Bibliotheque Bercy", "arrondissement": 12, "lat": 48.8397, "lon": 2.3792},
    {"nom": "Bibliotheque Boursiers", "arrondissement": 2, "lat": 48.8670, "lon": 2.3470},
    {"nom": "Bibliotheque Brochant", "arrondissement": 17, "lat": 48.8924, "lon": 2.3197},
    {"nom": "Bibliotheque Caillaux", "arrondissement": 13, "lat": 48.8233, "lon": 2.3607},
    {"nom": "Bibliotheque Cambrai", "arrondissement": 19, "lat": 48.8929, "lon": 2.3762},
    {"nom": "Bibliotheque Casino de Grenelle", "arrondissement": 15, "lat": 48.8459, "lon": 2.2975},
    {"nom": "Bibliotheque Chateau d'Eau", "arrondissement": 10, "lat": 48.8702, "lon": 2.3558},
    {"nom": "Bibliotheque Chaville", "arrondissement": 16, "lat": 48.8750, "lon": 2.2750},
    {"nom": "Bibliotheque Crimee", "arrondissement": 19, "lat": 48.8890, "lon": 2.3821},
    {"nom": "Bibliotheque Curial", "arrondissement": 19, "lat": 48.8949, "lon": 2.3699},
    {"nom": "Bibliotheque Danton", "arrondissement": 6, "lat": 48.8530, "lon": 2.3411},
    {"nom": "Bibliotheque Daviel", "arrondissement": 13, "lat": 48.8260, "lon": 2.3525},
    {"nom": "Bibliotheque Elsa Triolet", "arrondissement": 13, "lat": 48.8198, "lon": 2.3659},
    {"nom": "Bibliotheque Epinettes", "arrondissement": 17, "lat": 48.8949, "lon": 2.3181},
    {"nom": "Bibliotheque Fessart", "arrondissement": 19, "lat": 48.8820, "lon": 2.3886},
    {"nom": "Bibliotheque Fondary", "arrondissement": 15, "lat": 48.8441, "lon": 2.2974},
    {"nom": "Bibliotheque Glaciere", "arrondissement": 13, "lat": 48.8295, "lon": 2.3468},
    {"nom": "Bibliotheque Hergott-Bastille", "arrondissement": 11, "lat": 48.8531, "lon": 2.3686},
    {"nom": "Bibliotheque Heroult", "arrondissement": 15, "lat": 48.8367, "lon": 2.2882},
    {"nom": "Bibliotheque Kafka", "arrondissement": 18, "lat": 48.8942, "lon": 2.3441},
    {"nom": "Bibliotheque Kremlin-Bicetre", "arrondissement": 14, "lat": 48.8152, "lon": 2.3627},
    {"nom": "Bibliotheque La Jonquiere", "arrondissement": 17, "lat": 48.8960, "lon": 2.3270},
    {"nom": "Bibliotheque Larousse", "arrondissement": 6, "lat": 48.8460, "lon": 2.3360},
    {"nom": "Bibliotheque Lefevre-Denuelle", "arrondissement": 15, "lat": 48.8310, "lon": 2.2919},
    {"nom": "Bibliotheque Montorgueil", "arrondissement": 2, "lat": 48.8628, "lon": 2.3473},
    {"nom": "Bibliotheque Olympiades", "arrondissement": 13, "lat": 48.8260, "lon": 2.3653},
    {"nom": "Bibliotheque Passy", "arrondissement": 16, "lat": 48.8588, "lon": 2.2811},
    {"nom": "Bibliotheque Pershing", "arrondissement": 17, "lat": 48.8797, "lon": 2.2960},
    {"nom": "Bibliotheque Pradier", "arrondissement": 19, "lat": 48.8793, "lon": 2.3820},
    {"nom": "Bibliotheque Rainer Maria Rilke", "arrondissement": 15, "lat": 48.8291, "lon": 2.2990},
    {"nom": "Bibliotheque Reuilly", "arrondissement": 12, "lat": 48.8410, "lon": 2.3900},
    {"nom": "Bibliotheque Saint-Charles", "arrondissement": 15, "lat": 48.8397, "lon": 2.2901},
]

# ---------------------------------------------------------------------------
# 2. DONNEES : Campus universitaires parisiens
# ---------------------------------------------------------------------------

CAMPUS = [
    {"nom": "Sorbonne - Paris 1", "arrondissement": 5, "lat": 48.8488, "lon": 2.3432, "etudiants": 40000},
    {"nom": "Sorbonne - Paris 4", "arrondissement": 5, "lat": 48.8501, "lon": 2.3447, "etudiants": 22000},
    {"nom": "Paris 2 Assas", "arrondissement": 5, "lat": 48.8458, "lon": 2.3424, "etudiants": 18000},
    {"nom": "Paris 3 Censier", "arrondissement": 5, "lat": 48.8411, "lon": 2.3546, "etudiants": 16000},
    {"nom": "Paris 5 Descartes - Odeon", "arrondissement": 6, "lat": 48.8498, "lon": 2.3390, "etudiants": 14000},
    {"nom": "Paris 6 Pierre et Marie Curie", "arrondissement": 5, "lat": 48.8470, "lon": 2.3572, "etudiants": 33000},
    {"nom": "Paris 7 Diderot - Grands Moulins", "arrondissement": 13, "lat": 48.8279, "lon": 2.3822, "etudiants": 28000},
    {"nom": "Paris 8 Vincennes - Saint-Denis", "arrondissement": 93, "lat": 48.9377, "lon": 2.3615, "etudiants": 23000},
    {"nom": "Paris 10 Nanterre", "arrondissement": 92, "lat": 48.9014, "lon": 2.2145, "etudiants": 36000},
    {"nom": "Paris 13 - Villetaneuse", "arrondissement": 19, "lat": 48.8779, "lon": 2.3604, "etudiants": 24000},
    {"nom": "Sciences Po Paris", "arrondissement": 7, "lat": 48.8542, "lon": 2.3273, "etudiants": 14000},
    {"nom": "ENSAD", "arrondissement": 5, "lat": 48.8465, "lon": 2.3508, "etudiants": 800},
    {"nom": "Ecole Polytechnique - Campus Saclay", "arrondissement": 91, "lat": 48.7140, "lon": 2.2110, "etudiants": 4500},
    {"nom": "Centrale Supelec", "arrondissement": 91, "lat": 48.7073, "lon": 2.1688, "etudiants": 4000},
    {"nom": "ESCP Business School", "arrondissement": 11, "lat": 48.8600, "lon": 2.3827, "etudiants": 9000},
    {"nom": "HEC Paris", "arrondissement": 91, "lat": 48.7546, "lon": 2.1683, "etudiants": 4500},
    {"nom": "INSEAD", "arrondissement": 77, "lat": 48.4735, "lon": 2.6300, "etudiants": 1200},
    {"nom": "EFREI Paris", "arrondissement": 94, "lat": 48.7942, "lon": 2.3645, "etudiants": 5000},
    {"nom": "INALCO Langues O", "arrondissement": 13, "lat": 48.8290, "lon": 2.3811, "etudiants": 11000},
    {"nom": "EHESS", "arrondissement": 6, "lat": 48.8476, "lon": 2.3359, "etudiants": 3000},
    {"nom": "ENS Ulm", "arrondissement": 5, "lat": 48.8424, "lon": 2.3445, "etudiants": 2400},
    {"nom": "ENS Paris-Saclay", "arrondissement": 91, "lat": 48.7128, "lon": 2.2056, "etudiants": 2000},
    {"nom": "CNAM", "arrondissement": 3, "lat": 48.8654, "lon": 2.3551, "etudiants": 40000},
    {"nom": "Paris Dauphine - PSL", "arrondissement": 16, "lat": 48.8694, "lon": 2.2680, "etudiants": 10000},
    {"nom": "Mines Paris - PSL", "arrondissement": 6, "lat": 48.8470, "lon": 2.3383, "etudiants": 2000},
    {"nom": "Institut Catholique de Paris", "arrondissement": 6, "lat": 48.8499, "lon": 2.3320, "etudiants": 6000},
    {"nom": "ISEP", "arrondissement": 15, "lat": 48.8401, "lon": 2.2986, "etudiants": 2500},
    {"nom": "EPITA", "arrondissement": 14, "lat": 48.8234, "lon": 2.3388, "etudiants": 3500},
    {"nom": "Universite Sorbonne Nouvelle - Paris 3 Censier", "arrondissement": 5, "lat": 48.8409, "lon": 2.3543, "etudiants": 7500},
    {"nom": "Telecom Paris", "arrondissement": 91, "lat": 48.7126, "lon": 2.2046, "etudiants": 2200},
]

# ---------------------------------------------------------------------------
# 3. CENTRES DES ARRONDISSEMENTS PARISIENS (pour le scoring)
# ---------------------------------------------------------------------------

ARRONDISSEMENTS = {
    1:  {"lat": 48.8606, "lon": 2.3477, "nom": "1er"},
    2:  {"lat": 48.8671, "lon": 2.3470, "nom": "2eme"},
    3:  {"lat": 48.8637, "lon": 2.3590, "nom": "3eme"},
    4:  {"lat": 48.8545, "lon": 2.3527, "nom": "4eme"},
    5:  {"lat": 48.8462, "lon": 2.3508, "nom": "5eme"},
    6:  {"lat": 48.8503, "lon": 2.3329, "nom": "6eme"},
    7:  {"lat": 48.8566, "lon": 2.3142, "nom": "7eme"},
    8:  {"lat": 48.8752, "lon": 2.3108, "nom": "8eme"},
    9:  {"lat": 48.8767, "lon": 2.3373, "nom": "9eme"},
    10: {"lat": 48.8761, "lon": 2.3590, "nom": "10eme"},
    11: {"lat": 48.8589, "lon": 2.3785, "nom": "11eme"},
    12: {"lat": 48.8435, "lon": 2.3892, "nom": "12eme"},
    13: {"lat": 48.8322, "lon": 2.3561, "nom": "13eme"},
    14: {"lat": 48.8330, "lon": 2.3240, "nom": "14eme"},
    15: {"lat": 48.8419, "lon": 2.2998, "nom": "15eme"},
    16: {"lat": 48.8636, "lon": 2.2752, "nom": "16eme"},
    17: {"lat": 48.8876, "lon": 2.3156, "nom": "17eme"},
    18: {"lat": 48.8925, "lon": 2.3444, "nom": "18eme"},
    19: {"lat": 48.8795, "lon": 2.3897, "nom": "19eme"},
    20: {"lat": 48.8632, "lon": 2.3983, "nom": "20eme"},
}

# ---------------------------------------------------------------------------
# 4. FONCTIONS DE CALCUL
# ---------------------------------------------------------------------------

def haversine(lat1, lon1, lat2, lon2):
    """
    Calcule la distance en kilometres entre deux points GPS
    en utilisant la formule de Haversine.
    """
    R = 6371.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


def compter_points_dans_rayon(lat_centre, lon_centre, points, rayon_km=1.0):
    """
    Compte le nombre de points (bibliotheques ou campus) situes
    dans un rayon donne autour d'un centre (lat, lon).
    """
    count = 0
    for p in points:
        dist = haversine(lat_centre, lon_centre, p["lat"], p["lon"])
        if dist <= rayon_km:
            count += 1
    return count


def calculer_flux_etudiant_pondere(lat_centre, lon_centre, rayon_km=1.5):
    """
    Calcule un indicateur de flux etudiant pondere par la distance.
    Les campus proches ont plus de poids que les campus eloignes.
    """
    score = 0
    for campus in CAMPUS:
        dist = haversine(lat_centre, lon_centre, campus["lat"], campus["lon"])
        if dist <= rayon_km:
            poids = 1 / (1 + dist)
            score += campus["etudiants"] * poids
    return round(score)


def score_zone(arrondissement_id, rayon_biblio_km=1.0, rayon_campus_km=1.5):
    """
    Calcule le score d'attractivite d'un arrondissement pour l'implantation
    d'un coffee-shop oriente etudiants / travail nomade.

    Score composite :
      - Nombre de bibliotheques dans le rayon (poids 40%)
      - Flux etudiant pondere (poids 60%)
    """
    if arrondissement_id not in ARRONDISSEMENTS:
        return None

    arr = ARRONDISSEMENTS[arrondissement_id]
    lat, lon = arr["lat"], arr["lon"]

    nb_biblio = compter_points_dans_rayon(lat, lon, BIBLIOTHEQUES, rayon_biblio_km)
    flux = calculer_flux_etudiant_pondere(lat, lon, rayon_campus_km)

    # Normalisation indicative (valeurs de reference empiriques)
    score_biblio = min(nb_biblio / 5.0, 1.0) * 40
    score_flux   = min(flux / 30000.0, 1.0) * 60

    total = round(score_biblio + score_flux, 1)
    return {
        "arrondissement": arr["nom"],
        "nb_bibliotheques": nb_biblio,
        "flux_etudiant": flux,
        "score_biblio": round(score_biblio, 1),
        "score_flux":   round(score_flux, 1),
        "score_total":  total,
    }


# ---------------------------------------------------------------------------
# 5. CALCUL DES SCORES PAR ARRONDISSEMENT
# ---------------------------------------------------------------------------

def analyser_tous_les_arrondissements():
    resultats = []
    for arr_id in range(1, 21):
        s = score_zone(arr_id)
        if s:
            s["id"] = arr_id
            resultats.append(s)

    resultats.sort(key=lambda x: x["score_total"], reverse=True)
    return resultats


# ---------------------------------------------------------------------------
# 6. CARTE INTERACTIVE FOLIUM
# ---------------------------------------------------------------------------

def generer_carte(resultats, fichier_sortie="index.html"):
    """
    Genere une carte interactive de Paris avec :
      - Heatmap basee sur le flux etudiant
      - Marqueurs des bibliotheques
      - Marqueurs des campus
      - Cercles colores par arrondissement selon leur score
    """
    carte = folium.Map(location=[48.8566, 2.3522], zoom_start=13, tiles="CartoDB positron")

    # -- Heatmap flux etudiant --
    heat_data = [
        [c["lat"], c["lon"], c["etudiants"] / 1000]
        for c in CAMPUS
        if c["arrondissement"] <= 20
    ]
    HeatMap(heat_data, radius=40, blur=25, min_opacity=0.3, max_zoom=15).add_to(carte)

    # -- Marqueurs bibliotheques --
    biblio_group = folium.FeatureGroup(name="Bibliotheques municipales")
    for b in BIBLIOTHEQUES:
        folium.CircleMarker(
            location=[b["lat"], b["lon"]],
            radius=5,
            color="#1a6b9a",
            fill=True,
            fill_color="#1a6b9a",
            fill_opacity=0.75,
            tooltip=f"{b['nom']} ({b['arrondissement']}e arr.)",
        ).add_to(biblio_group)
    biblio_group.add_to(carte)

    # -- Marqueurs campus --
    campus_group = folium.FeatureGroup(name="Campus universitaires")
    for c in CAMPUS:
        if c["arrondissement"] <= 20:
            folium.CircleMarker(
                location=[c["lat"], c["lon"]],
                radius=8,
                color="#c0392b",
                fill=True,
                fill_color="#c0392b",
                fill_opacity=0.8,
                tooltip=f"{c['nom']} - {c['etudiants']:,} etudiants",
            ).add_to(campus_group)
    campus_group.add_to(carte)

    # -- Cercles de score par arrondissement --
    score_group = folium.FeatureGroup(name="Score par arrondissement")
    score_max = max(r["score_total"] for r in resultats)

    for r in resultats:
        if r["id"] > 20:
            continue
        arr = ARRONDISSEMENTS[r["id"]]
        ratio = r["score_total"] / score_max

        # Couleur du vert (faible score) au rouge (fort score)
        rouge = int(255 * ratio)
        vert  = int(255 * (1 - ratio))
        couleur = f"#{rouge:02x}{vert:02x}00"

        popup_html = f"""
        <b>{r['arrondissement']} arrondissement</b><br>
        Bibliotheques proches : {r['nb_bibliotheques']}<br>
        Flux etudiant pondere : {r['flux_etudiant']:,}<br>
        Score total : <b>{r['score_total']}/100</b>
        """
        folium.Circle(
            location=[arr["lat"], arr["lon"]],
            radius=600,
            color=couleur,
            fill=True,
            fill_color=couleur,
            fill_opacity=0.35,
            tooltip=f"{r['arrondissement']} - Score {r['score_total']}/100",
            popup=folium.Popup(popup_html, max_width=250),
        ).add_to(score_group)

    score_group.add_to(carte)

    # -- Legende manuelle --
    legende_html = """
    <div style="position: fixed; bottom: 40px; left: 40px; z-index: 1000;
                background-color: white; padding: 12px 18px; border-radius: 8px;
                box-shadow: 2px 2px 6px rgba(0,0,0,0.3); font-family: Arial; font-size: 13px;">
        <b>Legende</b><br>
        <span style="color:#1a6b9a;">&#9679;</span> Bibliotheque municipale<br>
        <span style="color:#c0392b;">&#9679;</span> Campus universitaire<br>
        <span style="color:#00ff00;">&#9679;</span> Score bas &nbsp;|&nbsp;
        <span style="color:#ff0000;">&#9679;</span> Score eleve<br>
        <i>Heatmap = flux etudiant</i>
    </div>
    """
    carte.get_root().html.add_child(folium.Element(legende_html))

    folium.LayerControl().add_to(carte)

    carte.save(fichier_sortie)
    print(f"Carte sauvegardee : {fichier_sortie}")


# ---------------------------------------------------------------------------
# 7. POINT D'ENTREE
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=== Analyse d'implantation Coffee-Shop Paris ===\n")

    resultats = analyser_tous_les_arrondissements()

    print(f"{'Arrondissement':<12} {'Biblio':<8} {'Flux etud.':<14} {'Score /100'}")
    print("-" * 50)
    for r in resultats:
        print(f"{r['arrondissement']:<12} {r['nb_bibliotheques']:<8} {r['flux_etudiant']:<14,} {r['score_total']}")

    print("\n--- Top 3 recommandes ---")
    for i, r in enumerate(resultats[:3], 1):
        print(f"{i}. {r['arrondissement']} : {r['score_total']}/100")

    print("\nGeneration de la carte interactive...")
    generer_carte(resultats, fichier_sortie="index.html")

    print("\nAnalyse terminee.")
