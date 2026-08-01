import streamlit as st
import requests

st.title("Hadith Nabawi SAW")


meriHbooks=requests.get("https://hadithapi.com/api/books?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e")

allBooksDATA= meriHbooks.json()["books"]


options=[]

for b in allBooksDATA:
    options.append(f"{b["bookName"]} | {b["bookSlug"]}")


itemBook=st.selectbox("choose the H book",options)

bookSlug=itemBook.split(" | ")[1]

st.write(bookSlug)

meriHChapters =requests.get(f"https://hadithapi.com/api/{bookSlug}/chapters?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e")

allChapDATA= meriHChapters.json()["chapters"]

optionsChap=[]

for c in allChapDATA:
    optionsChap.append(f"{c["chapterNumber"]} | {c["chapterArabic"]} | {c["chapterUrdu"]}")

itemchap=st.selectbox("choose the Chapters",optionsChap)
chapterNO=itemchap.split(" | ")[0]
hadith= requests.get(f"https://hadithapi.com/api/hadiths/?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e&book={bookSlug}&chapter={itemchap}&paginate={100000}")
books = [
    "sahih-bukhari",
    "sahih-muslim",
    "al-tirmidhi",
    "abu-dawood",
    "ibn-e-majah",
    "sunan-nasai"
]
hadith_no = st.number_input("Enter Hadith Number", min_value=1)
books = [
    "sahih-bukhari",
    "sahih-muslim",
    "al-tirmidhi",
    "abu-dawood",
    "sunan-nasai",
    "ibn-e-majah"
]
if st.button("Search All Books"):
    API_KEY = "$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e"
    for book in books:
        url = f"https://www.hadithapi.com/api/hadiths?apiKey={"$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e"}&book={book}&hadithNumber={hadith_no}"
        response = requests.get(url)
        data = response.json()
        if data.get("hadiths", {}).get("data"):
            h = data["hadiths"]["data"][0]
            st.subheader(book.replace("-", " ").title())
            st.write(f"📖 Hadith No: {h['hadithNumber']}")
            st.write(f"🕌 باب: {h['headingUrdu']}")
            st.write(h["hadithUrdu"])
            st.divider()
        else:
            st.warning(f"{book.replace('-', ' ').title()} mein Hadith No. {hadith_no} nahi mili.")