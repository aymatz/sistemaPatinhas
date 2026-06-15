import sqlite3


class SistemaResgate:
    def __init__(self, nome_banco="animais_resgatados.db"):
        self.conexao = sqlite3.connect(nome_banco)
        self.cursor = self.conexao.cursor()
        self.criar_tabela()

    def criar_tabela(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS animais (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                especie TEXT NOT NULL,
                raca TEXT,
                cor TEXT,
                porte TEXT,
                temperamento TEXT,
                necessidades_especiais TEXT,
                status TEXT DEFAULT 'Disponível'
            )
        """)
        self.conexao.commit()

    def cadastrar_animal(self):
        print("\n--- Cadastro ---")
        nome = input("Nome do animal: ").strip()
        especie = input("Espécie: ").strip()
        raca = input("Raça: ").strip()
        cor = input("Cor da pelagem: ").strip()
        porte = input("Porte: ").strip()
        temperamento = input("Temperamento: ").strip()
        necessidades = input("Necessidades especiais: ").strip()

        if not especie:
            print("Erro: Espécie é obrigatória.")
            return

        self.cursor.execute("""
            INSERT INTO animais (nome, especie, raca, cor, porte, temperamento, necessidades_especiais)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (nome if nome else "Sem nome", especie, raca, cor, porte, temperamento, necessidades))
        self.conexao.commit()
        print(f"Animal '{nome if nome else 'Sem nome'}' cadastrado com sucesso!")

    def listar_animais(self, apenas_disponiveis=True):
        print("\n--- Lista de animais cadastrados ---")
        if apenas_disponiveis:
            query = "SELECT * FROM animais WHERE status = 'Disponível'"
        else:
            query = "SELECT * FROM animais"

        self.cursor.execute(query)
        animais = self.cursor.fetchall()

        if not animais:
            print("Nenhum animal encontrado.")
            return False

        for anim in animais:
            print(f"ID: {anim[0]} | Nome: {anim[1]} | Espécie: {anim[2]} | Raça: {anim[3]} | Status: {anim[8]}")
            print(f"   Cor: {anim[4]} | Porte: {anim[5]} | Temperamento: {anim[6]}")
            if anim[7]:
                print(f"   ⚠️ Necessidades: {anim[7]}")
            print("-" * 50)
        return True

    def atualizar_animal(self):
        print("\n--- Atualizar dados ---")
        if not self.listar_animais(apenas_disponiveis=False):
            return

        try:
            id_animal = int(input("\nDigite o ID do animal que deseja alterar: "))
        except ValueError:
            print("ID inválido.")
            return

        self.cursor.execute("SELECT id FROM animais WHERE id = ?", (id_animal,))
        if not self.cursor.fetchone():
            print("Animal não encontrado.")
            return

        print("\nDeixe o campo em branco para manter o valor atual.")
        novo_nome = input("Novo Nome: ").strip()
        nova_raca = input("Nova Raça: ").strip()
        novo_porte = input("Novo Porte: ").strip()
        novo_temp = input("Novo Temperamento: ").strip()
        novas_nec = input("Novas Necessidades: ").strip()

        if novo_nome:
            self.cursor.execute("UPDATE animais SET nome = ? WHERE id = ?", (novo_nome, id_animal))
        if nova_raca:
            self.cursor.execute("UPDATE animais SET raca = ? WHERE id = ?", (nova_raca, id_animal))
        if novo_porte:
            self.cursor.execute("UPDATE animais SET porte = ? WHERE id = ?", (novo_porte, id_animal))
        if novo_temp:
            self.cursor.execute("UPDATE animais SET temperamento = ? WHERE id = ?", (novo_temp, id_animal))
        if novas_nec:
            self.cursor.execute("UPDATE animais SET necessidades_especiais = ? WHERE id = ?", (novas_nec, id_animal))

        self.conexao.commit()
        print("Dados atualizados com sucesso.")

    def dar_baixa(self):
        """Altera o status do animal para 'Adotado'."""
        print("\n--- Dar baixa ---")
        if not self.listar_animais(apenas_disponiveis=True):
            print("Não há animais disponíveis para adoção.")
            return

        try:
            id_animal = int(input("\nDigite o ID do animal adotado: "))
        except ValueError:
            print("ID inválido.")
            return

        self.cursor.execute("""
            UPDATE animais 
            SET status = 'Adotado' 
            WHERE id = ? AND status = 'Disponível'
        """, (id_animal,))
        self.conexao.commit()

        if self.cursor.rowcount > 0:
            print("Finalizada a baixa com sucesso")
        else:
            print("Não foi possível registrar a baixa.")

    def deletar_animal(self):
        print("\n--- Deletar registro de animal ---")
        if not self.listar_animais(apenas_disponiveis=False):
            return

        try:
            id_animal = int(input("\nDigite o ID do animal que deseja remover: "))
        except ValueError:
            print("ID inválido.")
            return

        self.cursor.execute("SELECT nome, especie FROM animais WHERE id = ?", (id_animal,))
        resultado = self.cursor.fetchone()

        if not resultado:
            print("Animal não encontrado.")
            return

        nome, especie = resultado
        confirmacao = input(
            f"Deletar registro de '{nome}' ({especie})? (S/N): ").strip().upper()

        if confirmacao == "S":
            self.cursor.execute("DELETE FROM animais WHERE id = ?", (id_animal,))
            self.conexao.commit()
            print("Registro excluído com sucesso.")
        else:
            print("Operação cancelada.")

    def fechar(self):
        self.conexao.close()


def menu():
    sistema = SistemaResgate()

    while True:
        print("\n===== ONG Patinhas =====")
        print("1. Cadastro")
        print("2. Listar animais registrados")
        print("3. Listar histórico")
        print("4. Atualizar dados")
        print("5. Dar baixa")
        print("6. Deletar registro")
        print("7. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            sistema.cadastrar_animal()
        elif opcao == "2":
            sistema.listar_animais(apenas_disponiveis=True)
        elif opcao == "3":
            sistema.listar_animais(apenas_disponiveis=False)
        elif opcao == "4":
            sistema.atualizar_animal()
        elif opcao == "5":
            sistema.dar_baixa()
        elif opcao == "6":
            sistema.deletar_animal()
        elif opcao == "7":
            print("Sistema encerrado.")
            sistema.fechar()
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
