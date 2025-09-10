meme_dict = {
            "CRINGE": "Coś wyjątkowo dziwnego lub zawstydzającego",
            "LOL": "Częsta reakcja na coś zabawnego",         
            "NEENJA": "inaczej ninja",
            "SKIBIDI": "coś fajnego",
            "SIGMA": "dobry chłop",
            }

word = input("Wpisz słowo, którego nie rozumiesz (używaj wielkich liter!): ")

if word in meme_dict.keys():
    # Co powinniśmy zrobić, jeśli słowo zostało znalezione?
    print("Znaczenie",meme_dict[word] )
    # Co powinniśmy zrobić, jeśli słowo nie zostało znalezione?
else:

    print("nie znam takiego słowa")
