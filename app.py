
import streamlit as st

# Заглавие
st.title("🎮 Моята колекция от игри")

st.write("Тук можете да разгледате моята колекция от компютърни игри.")

# Масиви с информация за игрите
games = [
    "Minecraft",
    "FIFA",
    "Minecraft Dungeons",
    "The Sims 4",
    "GTA V"
]

genres = [
    "Приключенска",
    "Спортна",
    "Екшън",
    "Симулация",
    "Екшън"
]

# Показване на всички игри
st.header("📚 Моите игри")

for i in range(len(games)):
    st.subheader(games[i])
    st.write("Жанр:", genres[i])
    st.divider()

# Проверка на игра
st.header("🔎 Провери игра")

game_name = st.text_input("Въведи име на игра:")

if st.button("Провери"):
    if game_name in games:
        st.success("Играта е в колекцията!")
    else:
        st.error("Тази игра не е намерена!")

# Избор на жанр
st.header("🎯 Избери любим жанр")

genre = st.selectbox(
    "Избери жанр:",
    ["Приключенска", "Спортна", "Екшън", "Симулация"]
)

if genre == "Приключенска":
    st.write("Обичате приключения!")

elif genre == "Спортна":
    st.write("Обичате спортни игри!")

elif genre == "Екшън":
    st.write("Обичате динамични игри!")

elif genre == "Симулация":
    st.write("Обичате игри, в които създавате свой свят!")

else:
    st.write("Няма избран жанр.")

# Брой игри
st.header("📊 Статистика")

st.write("Брой игри в колекцията:", len(games))
images = [
    https://www.playstation.com/en-bg/games/minecraft/?srsltid=AY6E961zI-j9DFLHcA0ceOTfyiVGZzP_yOs5QQ4kXaG3B8MmvyaR9GDy
    https://www.imdb.com/title/tt8020008/
    https://store.steampowered.com/app/1506830/FIFA_22/?l=bulgarian
    https://www.playstation.com/en-bg/games/minecraft-dungeons/?srsltid=AY6E962MJieaVNS4lHDM9xRih_GJ_4rzDMKBLkS_tIELkTp9F30WY5Rw
    https://www.amazon.com/dp/B00EFRN2IQ?lv=shuf&channelId=500&plpRedirect=mhFallback

]
