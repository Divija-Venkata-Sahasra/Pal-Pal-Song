import os
import time
import pygame

pygame.init()
pygame.mixer.init()

folder = os.path.dirname(os.path.abspath(__file__))
song_path = os.path.join(folder, "palpal.mp3")
pygame.mixer.music.load(song_path)

# Adjusted timestamps (in seconds) starting at the 17s vocal entry
# Note: Your existing lyric strings are preserved; adjust +-0.5s if your MP3 has a slightly different intro length
lyrics = [
    (17.0, "pal pal jeena muhaal"),
    (19.5, "mera tere bina"),
    (22.0, "ye saare nashe bekaar"),
    (24.5, "teri aankhon ke siwa"),
    (27.0, "ghar nahi jaata main bahar"),
    (29.5, "rehta tera intezar"),
    (31.5, "mere, khwabon mein aa na"),
    (34.0, "karke solah sringaar"),
    (36.5, "main ab kyu hosh mein aata nai"),
    (39.0, "sukoon ye dil kyu pata nai"),
    (41.5, "kyu todu khud se jo the waade"),
    (44.0, "je ab ye ishq nibahana nai"),
    (46.0, "main modoon tumse jo ye chehra"),
    (48.5, "dubara nazar milana nai"),
    (50.5, "ye duniya jaane mera dard"),
    (53.0, "tujhe ye nazar kyu aata nai"),
    (55.0, "soneya yun tera sharmana meri jaan na lele"),
    (57.5, "kaan ke peeche zulf chhupana meri jaan kya kehne"),
    (59.5, "zalima toba tera nakhra iske waar kya kehne"),
    (62.0, "tham ke bethe dil ko ghayal kahi haar na bethein"),
    (64.5, "teri nazrien mujhse kya kehti hai"),
    (67.0, "inme wafa bethi hai"),
    (69.5, "thodi thodi si razi"),
    (71.5, "thodi si khafa rehti hai"),
    (74.0, "log hai zaalim bade"),
    (76.5, "inme jafa dekhi hai"),
    (78.5, "ye duniya teri nahi"),
    (81.0, "maine tujhme haya dekhi hai"),
    (83.5, "pal pal jeena muhaal"),
    (86.0, "mera tere bina"),
    (88.5, "ye saare nashe bekaar"),
    (90.5, "teri aankhon ke siwa"),
    (93.0, "ghar nahi jaata main bahar"),
    (95.5, "rehta tera intezar"),
    (97.5, "mere, khwabon mein aa na"),
    (100.0, "karke solah sringaar"),
]

pygame.mixer.music.play()
print("\n========== PAL PAL ==========\n")

index = 0

while pygame.mixer.music.get_busy():
    # get_pos() returns elapsed audio playback in milliseconds
    current_time = pygame.mixer.music.get_pos() / 1000.0

    while index < len(lyrics) and current_time >= lyrics[index][0]:
        print(lyrics[index][1], flush=True)
        index += 1

    time.sleep(0.01)

pygame.quit()
print("\n========== SONG FINISHED ==========")
