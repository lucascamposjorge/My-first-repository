meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "VDD": "abreviação da palavra verdade",
            "BISCOITAR": "postar algo apenas para chamar a atenção",
            "HATER": "pessoa que está constantemente criticando os outros",
            "VLW": "abreviação da palavra valeu"}
print("Olá usuário! Bem vindo ao nosso dicionário moderno")
word = input("Digite uma palavra moderna que você não entende (escreva toda a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print(meme_dict[word],", gostaria de saber outra?")
    word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
else:
    print("infelizmente, não temos essa palvra salva no nosso banco de dados, gostaria de procurar alguma outra?")
    word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
