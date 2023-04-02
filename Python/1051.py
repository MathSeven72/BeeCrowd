def main():
    salary = float(input())

    if salary <= 2000.00:
        print("Isento")
    elif salary >= 2000.01 and salary <= 3000.00:
        impostos = ((salary - 2000.00)*0.08)
        print("R$ {:.2f}".format(impostos))
    elif salary >= 3000.01 and salary <= 4500.00:
        impostos = ((salary - 3000.00)*0.18)+(1000.00*0.08)
        print("R$ {:.2f}".format(impostos))
    elif salary >= 4500:
        impostos = ((salary - 4500.00)*0.28)+(1500*0.18)+(1000*0.08)
        print("R$ {:.2f}".format(impostos))


main()
