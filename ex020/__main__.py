from csv import excel

import peewee

db = peewee.SqliteDatabase("cad.db")

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)

    class Meta:
        database = db
        table_name = "tab_pessoa"
try:
    with db.connection_context():
        db.create_tables([Pessoa])
        print("Tabela criada com sucesso.")
except Exception as erro:
    print(f"Algo deu errado na criação da tabela: {erro}")

#Inclusão de pessoa
try:
    with db.connection_context():
        nova, status = Pessoa.get_or_create(nome="André", bairro="Bota Fogo")
        if status:
            print("Nova pessoa cadastrada com sucesso!")
        else:
            print("Não consegui cadastrar a pessoa.")
except Exception as erro:
    print(f"Algo deu errado na inclusão: {erro}")

#Alteração de dados
try:
    with db.connection_context():
        pess = Pessoa.get_by_id(10)
        pess.nome = "Barbara"
        pess.save()
        print("Dados alterados com sucesso!")
except Pessoa.DoesNotExist:
    print("A pessoa a ser alterada não foi encontrada.")

#Exclusão de dados
try:
    with db.connection_context():
        pess = Pessoa.get_by_id(4)
        pess.delete_instance()
        print("Registro apagada com sucesso")
except Pessoa.DoesNotExist:
    print("A pessoa a ser excluida não foi encontrada.")

#Listagem de pessoas
galera = Pessoa.select().order_by(Pessoa.nome)
for p in galera:
    print(f"{p.id}) {p.nome} - {p.bairro}")

nome_escolhido = Pessoa.select().where(Pessoa.nome == "Aleyxom")

if nome_escolhido.exists():
    for p in nome_escolhido:
        print(p.nome)
else:
    print("Pessoa não encontrada!")