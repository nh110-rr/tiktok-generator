import requests
from moviepy.editor import TextClip, CompositeVideoClip, concatenate_videoclips, ColorClip
import os

API_KEY = os.getenv("API_KEY")  # ⚠️ On récupère la clé API depuis Render

def get_match_data(match_id):
    url = f"https://api.football-data.org/v4/matches/{match_id}"
    headers = {"X-Auth-Token": API_KEY}
    r = requests.get(url, headers=headers)
    data = r.json()

    home = data['homeTeam']['name']
    away = data['awayTeam']['name']
    score_home = data['score']['fullTime']['home']
    score_away = data['score']['fullTime']['away']

    return {
        "home": home,
        "away": away,
        "score": f"{score_home} - {score_away}",
        "scorers": ["⚽ Données buteurs indisponibles (API gratuite)"]
    }

def create_text_scene(text, duration=3, fontsize=80, color="white", bg_color=(20,20,40)):
    bg = ColorClip(size=(1080,1920), color=bg_color, duration=duration)
    txt = TextClip(text, fontsize=fontsize, color=color, size=(1000,None), method="caption", align="center")
    txt = txt.set_position(("center","center")).set_duration(duration)
    return CompositeVideoClip([bg, txt])

def generate_video(match_id, filename):
    match_data = get_match_data(match_id)

    clips = []
    clips.append(create_text_scene(f"Résumé : {match_data['home']} vs {match_data['away']}", 4))
    clips.append(create_text_scene(f"Score : {match_data['home']} {match_data['score']} {match_data['away']}", 4, color="yellow"))

    for s in match_data["scorers"]:
        clips.append(create_text_scene(s, 3, color="cyan"))

    clips.append(create_text_scene("Qui a été le meilleur joueur ? 👀", 4, color="orange"))

    final_video = concatenate_videoclips(clips, method="compose")
    final_video.write_videofile(filename, fps=30)
