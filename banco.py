import sqlite3

class GerenciadorAlunos:
    def __init__(self, db_name='escola.db'):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
    
    def conectar(self):
        """Conectar ao banco de dados e criar cursor"""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.cursor = self.conn.cursor()
            print(f"✅ Conectado ao banco de dados {self.db_name}")
        except sqlite3.Error as e:
            print(f"❌ Erro ao conectar ao banco: {e}")
    
    def criar_tabela(self):
        """Criar tabela alunos se não existir"""
        try:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS alunos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    idade INTEGER NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            ''')
            self.conn.commit()
            print("✅ Tabela 'alunos' criada/verificada com sucesso!")
        except sqlite3.Error as e:
            print(f"❌ Erro ao criar tabela: {e}")
    
    def inserir_aluno(self, nome, idade, email):
        """Inserir um novo aluno na tabela"""
        try:
            self.cursor.execute('''
                INSERT INTO alunos (nome, idade, email)
                VALUES (?, ?, ?)
            ''', (nome, idade, email))
            self.conn.commit()
            print(f"✅ Aluno '{nome}' inserido com sucesso! (ID: {self.cursor.lastrowid})")
        except sqlite3.IntegrityError:
            print(f"❌ Erro: Email '{email}' já existe!")
        except sqlite3.Error as e:
            print(f"❌ Erro ao inserir aluno: {e}")
    
    def listar_todos(self):
        """Listar todos os alunos"""
        try:
            self.cursor.execute('SELECT * FROM alunos')
            alunos = self.cursor.fetchall()
            
            if not alunos:
                print("📭 Nenhum aluno cadastrado.")
                return
            
            print("\n📋 LISTA DE TODOS OS ALUNOS:")
            print("-" * 60)
            for aluno in alunos:
                print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Idade: {aluno[2]} | Email: {aluno[3]}")
            print("-" * 60)
            return alunos
        except sqlite3.Error as e:
            print(f"❌ Erro ao listar alunos: {e}")
    
    def buscar_por_id(self, id_aluno):
        """Buscar aluno por ID"""
        try:
            self.cursor.execute('SELECT * FROM alunos WHERE id = ?', (id_aluno,))
            aluno = self.cursor.fetchone()
            
            if aluno:
                print(f"\n🔍 ALUNO ENCONTRADO:")
                print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Idade: {aluno[2]} | Email: {aluno[3]}")
                return aluno
            else:
                print(f"❌ Aluno com ID {id_aluno} não encontrado.")
                return None
        except sqlite3.Error as e:
            print(f"❌ Erro ao buscar aluno: {e}")
    
    def atualizar_aluno(self, id_aluno, nome=None, idade=None, email=None):
        """Atualizar dados de um aluno"""
        try:
            # Verificar se o aluno existe
            self.cursor.execute('SELECT * FROM alunos WHERE id = ?', (id_aluno,))
            if not self.cursor.fetchone():
                print(f"❌ Aluno com ID {id_aluno} não encontrado.")
                return
            
            # Construir query dinamicamente baseado nos campos fornecidos
            campos = []
            valores = []
            
            if nome:
                campos.append("nome = ?")
                valores.append(nome)
            if idade is not None:
                campos.append("idade = ?")
                valores.append(idade)
            if email:
                campos.append("email = ?")
                valores.append(email)
            
            if not campos:
                print("ℹ️  Nenhum campo para atualizar.")
                return
            
            valores.append(id_aluno)
            query = f"UPDATE alunos SET {', '.join(campos)} WHERE id = ?"
            
            self.cursor.execute(query, valores)
            self.conn.commit()
            print(f"✅ Aluno ID {id_aluno} atualizado com sucesso!")
            
            # Mostrar aluno atualizado
            self.buscar_por_id(id_aluno)
            
        except sqlite3.IntegrityError:
            print(f"❌ Erro: Email '{email}' já existe!")
        except sqlite3.Error as e:
            print(f"❌ Erro ao atualizar aluno: {e}")
    
    def deletar_aluno(self, id_aluno):
        """Deletar aluno por ID"""
        try:
            # Verificar se o aluno existe
            self.cursor.execute('SELECT * FROM alunos WHERE id = ?', (id_aluno,))
            aluno = self.cursor.fetchone()
            
            if not aluno:
                print(f"❌ Aluno com ID {id_aluno} não encontrado.")
                return
            
            print(f"🗑️  ALUNO A SER EXCLUÍDO:")
            print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Idade: {aluno[2]} | Email: {aluno[3]}")
            
            confirmacao = input("❓ Confirmar exclusão? (s/N): ").lower()
            if confirmacao == 's':
                self.cursor.execute('DELETE FROM alunos WHERE id = ?', (id_aluno,))
                self.conn.commit()
                print(f"✅ Aluno ID {id_aluno} excluído com sucesso!")
                
                # Listar alunos restantes
                print("\n📋 ALUNOS RESTANTES:")
                self.listar_todos()
            else:
                print("⚠️  Exclusão cancelada.")
                
        except sqlite3.Error as e:
            print(f"❌ Erro ao deletar aluno: {e}")
    
    def inserir_dados_exemplo(self):
        """Inserir dados de exemplo"""
        alunos_exemplo = [
            ('Ana Silva', 20, 'ana.silva@email.com'),
            ('Carlos Oliveira', 22, 'carlos.oliveira@email.com'),
            ('Mariana Santos', 19, 'mariana.santos@email.com')
        ]
        
        for nome, idade, email in alunos_exemplo:
            self.inserir_aluno(nome, idade, email)
    
    def fechar_conexao(self):
        """Fechar conexão com o banco"""
        if self.conn:
            self.conn.close()
            print("🔌 Conexão com o banco fechada.")

def main():
    # Criar instância do gerenciador
    gerenciador = GerenciadorAlunos()
    
    try:
        # 1) Conectar ao banco
        gerenciador.conectar()
        
        # 2) Criar tabela
        gerenciador.criar_tabela()
        
        # 3) Inserir registros de exemplo
        print("\n" + "="*50)
        print("INSERINDO DADOS DE EXEMPLO")
        print("="*50)
        gerenciador.inserir_dados_exemplo()
        
        # 4) Listar todos os alunos
        print("\n" + "="*50)
        print("LISTANDO TODOS OS ALUNOS")
        print("="*50)
        gerenciador.listar_todos()
        
        # 5) Buscar aluno por ID
        print("\n" + "="*50)
        print("BUSCANDO ALUNO POR ID")
        print("="*50)
        gerenciador.buscar_por_id(1)  # Buscar aluno com ID 1
        
        # 6) Atualizar registro
        print("\n" + "="*50)
        print("ATUALIZANDO REGISTRO")
        print("="*50)
        gerenciador.atualizar_aluno(2, nome="Carlos Eduardo", idade=23)
        
        # 7) Deletar registro
        print("\n" + "="*50)
        print("DELETANDO REGISTRO")
        print("="*50)
        gerenciador.deletar_aluno(3)  # Deletar aluno com ID 3
        
        # Listar final para confirmar operações
        print("\n" + "="*50)
        print("SITUAÇÃO FINAL DO BANCO")
        print("="*50)
        gerenciador.listar_todos()
        
    finally:
        # Fechar conexão
        gerenciador.fechar_conexao()

if __name__ == "__main__":
    main()