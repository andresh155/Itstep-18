while True:
    s=input ("введіть яке завдання открити (1-3)")
    match s:
        case "1":
            print("To be ")
            print("or not")
            print("to be ")
        case "2":
            print('"Life is what happens \n     when \n     you are busy making other plans \n     John Lennon "')
        case "3":
            print('"The best way to predict the future')
            print ("     is to")
            print('          invent it"')
            print("              Alan Kay")
        case _ :
            print("Невірний вибір, спробуйте ще раз")
