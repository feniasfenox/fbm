
print("************ Sistema Farmaceutico de Recomendação ************")

while True:
    print("\nDigite os dados do cliente:")

    nome=input("Nome: ")
    idade = int(input("Idade: "))
    genero = input("Gênero (M/F): ")
    sintoma = input("Sintoma relatado (ex: dor de cabeca, gripe, insonia, cansaco, anemia): ").lower()

    if "gripe" in sintoma or "tosse" in sintoma or "febre" in sintoma:
        recomendacao = ["Paracetamol", "Xarope de Mel", "Vitamina C"]
    elif "dor" in sintoma or "cabeca" in sintoma:
        recomendacao = ["Parastamol","Ibuprofeno", "Analgésico Comum"]
    elif "insonia" in sintoma or "sono" in sintoma:
        recomendacao = ["Chá calmante", "Suplemento de melatonina"]
    elif "fadigma" in sintoma:
        recomendacao = ["Complexo vitamínico B", "Suplemento energético"]
    elif "anemia" in sintoma or "sangui" in sintoma:
        recomendacao = ["Suplemento de Ferro", "Ácido Fólico", "Vitamina B12"]
    else:
        recomendacao = ["Consultar um Medico para avaliação"]

    print("\n--- Recomendações de produtos ---")
    for produto in recomendacao:
        print("-", produto)

    continuar = input("\nPretende atender outro cliente? (s/n): ").strip().lower()
    if continuar != "s":
        print("\nEncerrando o sistema...!")
        break
    

