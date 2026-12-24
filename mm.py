import random
upai1 = 0
upai2 = 0
while max(upai1, upai2) < 20:
    san1 = random.randint(1, 6)
    san2 = random.randint(1, 6)
    print("1-ойунчу саны: ", san1)
    print("2-ойунчу саны: ", san2)

    if san1 > san2:
        upai1 += 1
        print("1-ойунчу утту!")
    elif san2 > san1:
        upai2 += 1
        print("2-ойунчу утту!")
    else:
        print("Тең ойнотушту!")

    print("жалпы упайлар: 1-ойунчу: ", upai1, " 2-ойунчу: ", upai2)
    print("-----------------------------")

    if upai1 >= 3:
        print("1-ойунчу утту!")
        break
    elif upai2 >= 3:
        print("2-ойунчу утту!")
        break
    if san1 > san2:
        upai1 += 1
        print("1-ойунчу утту!")
    elif san2 > san1:
        upai2 += 1
        print("2-ойунчу утту!")
    else:
        print("Тең ойнотушту!")

    if upai1 >= 3:
        print("1-ойунчу утту!")
        break
    elif upai2 >= 3:
        print("2-ойунчу утту!")
        break

