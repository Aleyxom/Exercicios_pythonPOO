import peewee

db = peewee.SqliteDatabase("cad.db")

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)

    class Meta:
        database = db
        table_name = "tab_pessoa"

db.connect()
db.create_tables([Pessoa])

#Listagem de pessoas
galera = Pessoa.select().order_by(Pessoa.nome)

#print(galera.sql())

for p in galera:
    print(f"{p.id}) {p.nome} - {p.bairro}")

nome_escolhido = Pessoa.select().where(Pessoa.nome == "Aleyxom")

if nome_escolhido.exists():
    for p in nome_escolhido:
        print(p.nome)
else:
    print("Pessoa não encontrada!")


db.close()