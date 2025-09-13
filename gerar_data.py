# gerar_data.py
from faker import Faker
import random

fake = Faker('pt_BR')

# Quantidade de registros
NUM_CLIENTES = 50
NUM_PRODUTOS = 50
NUM_PEDIDOS = 100
MAX_ITENS_PEDIDO = 5

# Listas para armazenar IDs
clientes_ids = []
produtos_ids = []

# ----------------------------
# Clientes
# ----------------------------
print("-- Clientes")
for i in range(1, NUM_CLIENTES + 1):
    nome = fake.name()
    email = fake.email()
    cidade = fake.city()
    clientes_ids.append(i)
    print(f"INSERT INTO clientes (id_cliente, nome, email, cidade) VALUES ({i}, '{nome}', '{email}', '{cidade}');")

# ----------------------------
# Produtos
# ----------------------------
print("\n-- Produtos")
categorias = ['Maquiagem', 'Perfumaria', 'Cuidados Pessoais', 'Acessórios', 'Cosméticos']
for i in range(1, NUM_PRODUTOS + 1):
    nome = fake.word().capitalize() + " " + random.choice(['Batom', 'Base', 'Paleta', 'Perfume', 'Hidratante'])
    categoria = random.choice(categorias)
    preco = round(random.uniform(10, 200), 2)
    produtos_ids.append(i)
    print(f"INSERT INTO produtos (id_produto, nome, categoria, preco) VALUES ({i}, '{nome}', '{categoria}', {preco});")

# ----------------------------
# Pedidos
# ----------------------------
print("\n-- Pedidos")
pedidos_ids = []
for i in range(1, NUM_PEDIDOS + 1):
    cliente_id = random.choice(clientes_ids)
    data = fake.date_between(start_date='-6M', end_date='today')
    pedidos_ids.append(i)
    # Inicialmente valor_total = 0, vamos atualizar depois
    print(f"INSERT INTO pedidos (id_pedido, id_cliente, data_pedido, valor_total) VALUES ({i}, {cliente_id}, '{data}', 0);")

# ----------------------------
# Itens de pedidos
# ----------------------------
print("\n-- Itens de pedidos")
item_id = 1
for pedido_id in pedidos_ids:
    num_itens = random.randint(1, MAX_ITENS_PEDIDO)
    produtos_pedido = random.sample(produtos_ids, num_itens)
    valor_total_pedido = 0
    for prod_id in produtos_pedido:
        quantidade = random.randint(1, 3)
        preco_unitario = round(random.uniform(10, 200), 2)
        valor_total_pedido += preco_unitario * quantidade
        print(f"INSERT INTO itens_pedido (id_item, id_pedido, id_produto, quantidade, preco_unitario) VALUES ({item_id}, {pedido_id}, {prod_id}, {quantidade}, {preco_unitario});")
        item_id += 1
    # Atualizar valor_total do pedido
    print(f"UPDATE pedidos SET valor_total = {round(valor_total_pedido,2)} WHERE id_pedido = {pedido_id};")
