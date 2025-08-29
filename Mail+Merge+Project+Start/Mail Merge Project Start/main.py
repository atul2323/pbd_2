
name_holder="[name]"
with  open("./Input/Names/invited_names.txt") as file_name:
    names=file_name.readlines()

with  open("./Input/Letters/starting_letter.txt") as letter_file:
    letter_mal=letter_file.read()
    for name in names:
        stripped_name=name.strip()
        x=letter_mal.replace(name_holder,stripped_name)
        print(x)
        with open(f"output/ReadyToSend/letter_from{stripped_name}.txt",mode="w") as email_file:
            email_file.write(x)
