import csv

def obter_tipo_imovel():
    while True:
        tipo = input("Digite o tipo de imóvel (apartamento, casa, estudio): ").lower().strip()
        if tipo in ['apartamento', 'casa', 'estudio']:
            return tipo
        else:
            print("Tipo inválido. Por favor, digite 'apartamento', 'casa' ou 'estudio'.")

def obter_numero_quartos(tipo_imovel):
    if tipo_imovel in ['apartamento', 'casa']:
        while True:
            quartos_input = input("Quantos quartos (1 ou 2)? (Padrão 1): ").strip()
            if quartos_input in ['1', '2']:
                return int(quartos_input)
            elif quartos_input == '':
                return 1
            else:
                print("Por favor, digite 1 ou 2.")
    return 1

def obter_garagem(tipo_imovel):
    if tipo_imovel in ['apartamento', 'casa']:
        garagem_input = input("Deseja incluir vaga(s) de garagem? (s/n) (Padrão n): ").lower().strip()
        if garagem_input in ['s', 'sim', 'y', 'yes']:
            vagas_input = input("Quantas vagas? (Padrão 1): ").strip()
            vagas = int(vagas_input) if vagas_input.isdigit() else 1
            return True, vagas
    return False, 0

def obter_estacionamento(tipo_imovel):
    if tipo_imovel == 'estudio':
        estacionamento_input = input("Deseja incluir vaga(s) de estacionamento? (s/n) (Padrão n): ").lower().strip()
        if estacionamento_input in ['s', 'sim', 'y', 'yes']:
            vagas_input = input("Quantas vagas no total? (Mínimo 2): ").strip()
            vagas = int(vagas_input) if vagas_input.isdigit() and int(vagas_input) >= 2 else 2
            return True, vagas
    return False, 0

def obter_tem_filhos(tipo_imovel):
    if tipo_imovel == 'apartamento':
        filhos_input = input("Você tem filhos? (s/n) (Padrão s): ").lower().strip()
        if filhos_input in ['n', 'nao', 'no']:
            return False
    return True

def calcular_aluguel(tipo, quartos, tem_garagem, vagas_garagem, tem_estacionamento, vagas_estacionamento, tem_filhos):
    valor_base = 0

    if tipo == 'apartamento':
        valor_base = 700.00
        if quartos == 2:
            valor_base += 200.00
    elif tipo == 'casa':
        valor_base = 900.00
        if quartos == 2:
            valor_base += 250.00
    elif tipo == 'estudio':
        valor_base = 1200.00

    if tem_garagem:
        valor_base += vagas_garagem * 300.00

    if tem_estacionamento:
        valor_base += 250.00
        if vagas_estacionamento > 2:
            valor_base += (vagas_estacionamento - 2) * 60.00

    if tipo == 'apartamento' and not tem_filhos:
        valor_base *= 0.95

    return valor_base

def gerar_csv_parcelas(valor_mensal, nome_arquivo="parcelas_orcamento.csv"):
    with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Parcela", "Valor (R$)"])
        for i in range(1, 13):
            writer.writerow([f"Parcela {i}", f"{valor_mensal:.2f}"])
    print(f"\nArquivo CSV '{nome_arquivo}' gerado com sucesso!")

def main():
    print("Bem-vindo à Imobiliária R.M - Geração de Orçamento")
    print("-" * 50)

    tipo_imovel = obter_tipo_imovel()
    quartos = obter_numero_quartos(tipo_imovel)
    tem_garagem, vagas_garagem = obter_garagem(tipo_imovel)
    tem_estacionamento, vagas_estacionamento = obter_estacionamento(tipo_imovel)
    tem_filhos = obter_tem_filhos(tipo_imovel)

    valor_mensal = calcular_aluguel(tipo_imovel, quartos, tem_garagem, vagas_garagem, tem_estacionamento, vagas_estacionamento, tem_filhos)
    valor_contrato = 2000.00

    print("\n--- Orçamento Gerado ---")
    print(f"Tipo de Imóvel: {tipo_imovel.capitalize()}")
    if tipo_imovel in ['apartamento', 'casa']:
        print(f"Número de Quartos: {quartos}")
    print(f"Tem Garagem: {'Sim' if tem_garagem else 'Não'}")
    if tem_garagem:
        print(f"Vagas de Garagem: {vagas_garagem}")
    print(f"Tem Estacionamento: {'Sim' if tem_estacionamento else 'Não'}")
    if tem_estacionamento:
        print(f"Vagas de Estacionamento: {vagas_estacionamento}")
    print(f"Tem Filhos (Desconto se não para apartamentos): {'Sim' if tem_filhos else 'Não'}")
    print(f"\nValor Mensal do Aluguel: R$ {valor_mensal:.2f}")
    print(f"Valor Total do Contrato: R$ {valor_contrato:.2f}")
    print(f"Valor do Contrato (até 5x): R$ {valor_contrato / 5:.2f} por parcela")

    gerar_csv = input("\nDeseja gerar um arquivo CSV com as 12 parcelas do aluguel? (s/n): ").lower().strip()
    if gerar_csv in ['s', 'sim', 'y', 'yes']:
        nome_csv = input("Nome do arquivo CSV (pressione Enter para usar 'parcelas_orcamento.csv'): ").strip()
        if not nome_csv:
            nome_csv = "parcelas_orcamento.csv"
        if not nome_csv.endswith('.csv'):
             nome_csv += '.csv'
        gerar_csv_parcelas(valor_mensal, nome_csv)

    print("\nObrigado por usar o sistema da Imobiliária R.M!")

if _name_ == "_main_":
    main()
